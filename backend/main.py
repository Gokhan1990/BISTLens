from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any, Optional
import analytics
import storage
import asyncio

app = FastAPI(title="BIST Analytics API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Hardcoded lists of BIST30 and BIST100 stocks based on 2024 index components
BIST30_STOCKS = [
    "AKBNK.IS", "ALARK.IS", "ASELS.IS", "ASTOR.IS", "BIMAS.IS",
    "BRSAN.IS", "CIMSA.IS", "CWENE.IS", "DOAS.IS", "EKGYO.IS",
    "ENJSA.IS", "ENKAI.IS", "EREGL.IS", "FROTO.IS", "GARAN.IS",
    "GUBRF.IS", "HEKTS.IS", "ISCTR.IS", "KCHOL.IS", "KONTR.IS",
    "KOZAA.IS", "KOZAL.IS", "KRDMD.IS", "MGROS.IS", "ODAS.IS",
    "OYAKC.IS", "PETKM.IS", "PGSUS.IS", "SAHOL.IS", "SASA.IS",
    "SISE.IS", "TAVHL.IS", "TCELL.IS", "THYAO.IS", "TOASO.IS",
    "TUPRS.IS", "YKBNK.IS"
]

# We include top BIST100 stocks. BIST30 is a subset of BIST100.
BIST100_STOCKS = list(set(BIST30_STOCKS + [
    "AEFES.IS", "AGHOL.IS", "AHGAZ.IS", "AKCNS.IS", "AKFGY.IS",
    "AKSA.IS", "AKSEN.IS", "ALBRK.IS", "ALFAS.IS", "ARCLK.IS",
    "AYDEM.IS", "BAGFS.IS", "BERA.IS", "BIENY.IS", "BIOEN.IS",
    "BOBET.IS", "BRYAT.IS", "BUCIM.IS", "CANTE.IS", "CCOLA.IS",
    "CEMTS.IS", "CIMSA.IS", "DOHOL.IS", "ECILC.IS", "ECZYT.IS",
    "EGEEN.IS", "ENERY.IS", "EUPWR.IS", "EUREN.IS", "GESAN.IS",
    "GLYHO.IS", "GOODY.IS", "GSDHO.IS", "GWIND.IS", "HALKB.IS",
    "IMASM.IS", "INVEO.IS", "ISGYO.IS", "ISMEN.IS", "IZENR.IS",
    "KARSN.IS", "KAYSE.IS", "KCAER.IS", "KMPUR.IS", "KORDS.IS",
    "KZBGY.IS", "MAVI.IS", "MIATK.IS", "QUAGR.IS", "SAFKR.IS",
    "SELEC.IS", "SKBNK.IS", "SMRTG.IS", "SOKM.IS", "TATGD.IS",
    "TKFEN.IS", "TSKB.IS", "TTKOM.IS", "TTRAK.IS", "TUKAS.IS",
    "ULKER.IS", "VAKBN.IS", "VESBE.IS", "VESTL.IS", "YEOTK.IS",
    "YYLGD.IS", "ZOREN.IS"
]))

# In-memory cache
analysis_cache: Dict[str, Any] = {}

@app.get("/stocks")
async def list_stocks(index: Optional[str] = Query(None, description="Filter by index (bist30 or bist100)")):
    if index and index.lower() == "bist30":
        return {"stocks": BIST30_STOCKS}
    return {"stocks": BIST100_STOCKS}

@app.get("/stocks/{symbol}")
async def get_stock_analysis(symbol: str):
    # Support filtering check based on dynamic lists
    if symbol not in BIST100_STOCKS:
        # Check if valid format
        if not symbol.endswith(".IS"):
            raise HTTPException(status_code=400, detail="Invalid BIST symbol format. Must end with .IS")

    if symbol in analysis_cache:
        return analysis_cache[symbol]

    try:
        data = analytics.analyze_stock(symbol)
        analysis_cache[symbol] = data

        # Write to obsidian
        storage.write_stock_analysis(data)

        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analysis/daily")
async def get_daily_summary(index: Optional[str] = Query("bist30", description="Filter by index (bist30 or bist100)")):
    results = []

    target_stocks = BIST30_STOCKS if index and index.lower() == "bist30" else BIST100_STOCKS

    for symbol in target_stocks:
        try:
            if symbol in analysis_cache:
                results.append(analysis_cache[symbol])
            else:
                data = analytics.analyze_stock(symbol)
                analysis_cache[symbol] = data
                storage.write_stock_analysis(data)
                results.append(data)
        except Exception as e:
            print(f"Error analyzing {symbol}: {e}")

    storage.write_daily_summary(results)

    bullish = len([r for r in results if r["trend"] == "bullish"])
    bearish = len([r for r in results if r["trend"] == "bearish"])

    return {
        "analyzed": len(results),
        "bullish": bullish,
        "bearish": bearish,
        "neutral": len(results) - bullish - bearish,
        "results": results,
        "index": index or "bist100"
    }

@app.post("/refresh")
async def refresh_data(index: Optional[str] = Query("bist30", description="Filter by index (bist30 or bist100)")):
    analysis_cache.clear()
    return await get_daily_summary(index=index)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

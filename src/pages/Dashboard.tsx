import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';
import { RefreshCw, TrendingUp, TrendingDown, Minus } from 'lucide-react';

const API_URL = 'http://localhost:8001';

export default function Dashboard() {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  const fetchDashboard = async () => {
    setLoading(true);
    try {
      const res = await axios.get(`${API_URL}/analysis/daily`);
      setData(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleRefresh = async () => {
    setLoading(true);
    try {
      const res = await axios.post(`${API_URL}/refresh`);
      setData(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboard();
  }, []);

  if (loading) return <div className="text-center p-8">Loading market data...</div>;
  if (!data) return <div className="text-center p-8 text-red-500">Failed to load data</div>;

  return (
    <div className="bg-white p-6 rounded-lg shadow-md">
      <div className="flex justify-between items-center mb-6">
        <h2 className="text-2xl font-bold">Market Overview</h2>
        <button
          onClick={handleRefresh}
          className="flex items-center gap-2 bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          <RefreshCw size={16} /> Refresh
        </button>
      </div>

      <div className="grid grid-cols-3 gap-4 mb-8">
        <div className="bg-green-100 p-4 rounded text-green-800 text-center">
          <div className="text-3xl font-bold">{data.bullish}</div>
          <div>Bullish</div>
        </div>
        <div className="bg-red-100 p-4 rounded text-red-800 text-center">
          <div className="text-3xl font-bold">{data.bearish}</div>
          <div>Bearish</div>
        </div>
        <div className="bg-gray-100 p-4 rounded text-gray-800 text-center">
          <div className="text-3xl font-bold">{data.neutral}</div>
          <div>Neutral</div>
        </div>
      </div>

      <table className="w-full text-left">
        <thead>
          <tr className="bg-gray-50 border-b">
            <th className="p-3">Symbol</th>
            <th className="p-3">Price</th>
            <th className="p-3">Trend</th>
            <th className="p-3">RSI</th>
            <th className="p-3">MACD</th>
            <th className="p-3">Momentum (1M)</th>
            <th className="p-3">Action</th>
          </tr>
        </thead>
        <tbody>
          {data.results.map((stock: any) => (
            <tr key={stock.symbol} className="border-b hover:bg-gray-50">
              <td className="p-3 font-semibold">{stock.symbol}</td>
              <td className="p-3">₺{stock.current_price}</td>
              <td className="p-3 flex items-center gap-1">
                {stock.trend === 'bullish' && <span className="text-green-600 flex items-center"><TrendingUp size={16}/> Bullish</span>}
                {stock.trend === 'bearish' && <span className="text-red-600 flex items-center"><TrendingDown size={16}/> Bearish</span>}
                {stock.trend === 'neutral' && <span className="text-gray-600 flex items-center"><Minus size={16}/> Neutral</span>}
              </td>
              <td className="p-3">{stock.indicators.rsi}</td>
              <td className="p-3">{stock.indicators.macd}</td>
              <td className="p-3">{stock.indicators.momentum}%</td>
              <td className="p-3">
                <Link to={`/stock/${stock.symbol}`} className="text-blue-600 hover:underline">
                  View Detail
                </Link>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

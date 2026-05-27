import { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import axios from 'axios';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar } from 'recharts';
import { ArrowLeft } from 'lucide-react';

const API_URL = 'http://localhost:8001';

export default function StockDetail() {
  const { symbol } = useParams();
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStock = async () => {
      try {
        const res = await axios.get(`${API_URL}/stocks/${symbol}`);
        setData(res.data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    fetchStock();
  }, [symbol]);

  if (loading) return <div className="text-center p-8">Loading stock data...</div>;
  if (!data) return <div className="text-center p-8 text-red-500">Failed to load data</div>;

  return (
    <div className="bg-white p-6 rounded-lg shadow-md">
      <Link to="/" className="flex items-center gap-2 text-blue-600 hover:underline mb-6">
        <ArrowLeft size={16} /> Back to Dashboard
      </Link>

      <div className="flex justify-between items-end mb-8">
        <div>
          <h2 className="text-3xl font-bold">{data.symbol}</h2>
          <div className="text-2xl mt-2">₺{data.current_price}</div>
        </div>
        <div className={`text-lg font-semibold capitalize px-4 py-2 rounded
          ${data.trend === 'bullish' ? 'bg-green-100 text-green-800' :
            data.trend === 'bearish' ? 'bg-red-100 text-red-800' : 'bg-gray-100 text-gray-800'}`}>
          {data.trend}
        </div>
      </div>

      <div className="grid grid-cols-4 gap-4 mb-8">
        <div className="border p-4 rounded">
          <div className="text-gray-500 text-sm">RSI (14)</div>
          <div className="text-xl font-semibold">{data.indicators.rsi}</div>
        </div>
        <div className="border p-4 rounded">
          <div className="text-gray-500 text-sm">MACD</div>
          <div className="text-xl font-semibold">{data.indicators.macd}</div>
        </div>
        <div className="border p-4 rounded">
          <div className="text-gray-500 text-sm">Volatility (Ann.)</div>
          <div className="text-xl font-semibold">{data.indicators.volatility}%</div>
        </div>
        <div className="border p-4 rounded">
          <div className="text-gray-500 text-sm">Momentum (1M)</div>
          <div className="text-xl font-semibold">{data.indicators.momentum}%</div>
        </div>
      </div>

      <div className="mb-8">
        <h3 className="text-xl font-bold mb-4">Price History</h3>
        <div className="h-[300px]">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={data.history}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis domain={['auto', 'auto']} />
              <Tooltip />
              <Line type="monotone" dataKey="price" stroke="#2563eb" dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="mb-8">
        <h3 className="text-xl font-bold mb-4">RSI (14)</h3>
        <div className="h-[200px]">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={data.history}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis domain={[0, 100]} />
              <Tooltip />
              <Line type="monotone" dataKey="rsi" stroke="#9333ea" dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div>
        <h3 className="text-xl font-bold mb-4">Volume</h3>
        <div className="h-[200px]">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data.history}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="volume" fill="#94a3b8" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}

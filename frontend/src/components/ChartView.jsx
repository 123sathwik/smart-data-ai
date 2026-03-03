import React, { useMemo } from 'react';
import {
    ResponsiveContainer,
    LineChart,
    Line,
    BarChart,
    Bar,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    XAxis as RechartsXAxis // Workaround for naming conflict if needed
} from 'recharts';
import { Clock, ShieldCheck, Code, BarChart3, TrendingUp } from 'lucide-react';
import { formatLabel } from '../utils/labelFormatter';

const ChartView = ({ data }) => {
    const isLine = data.chart_type === 'line';

    // 1. DYNAMIC KEY DETECTION (Step 7)
    const chartData = useMemo(() => {
        if (!data.data || data.data.length === 0) return [];

        const keys = Object.keys(data.data[0]);
        const xKey = keys.find(k => k.toLowerCase().includes('date') || k.toLowerCase().includes('time') || k.toLowerCase().includes('admission')) || keys[0] || 'id';

        // 2. STRICT DATE SORT FIX (Step 8)
        const sorted = [...data.data].sort((a, b) => {
            const valA = a[xKey];
            const valB = b[xKey];

            const dateA = Date.parse(valA);
            const dateB = Date.parse(valB);

            if (!isNaN(dateA) && !isNaN(dateB)) {
                return dateA - dateB;
            }

            // Fallback for non-date sorting
            if (typeof valA === 'number' && typeof valB === 'number') {
                return valA - valB;
            }
            return String(valA).localeCompare(String(valB));
        });

        return {
            items: sorted,
            xKey,
            yKey: keys.find(k => k !== xKey && typeof data.data[0][k] === 'number') || keys[1] || 'value'
        };
    }, [data]);

    // 3. EMPTY DATA HANDLING (Step 9)
    if (!data.data || data.data.length === 0) {
        return (
            <div className="bg-slate-900 border border-slate-800 p-12 rounded-3xl text-center">
                <p className="text-slate-500 font-medium">No data available to visualize.</p>
            </div>
        );
    }

    const { items, xKey, yKey } = chartData;

    return (
        <div className="bg-slate-900 border border-slate-800 p-8 rounded-3xl shadow-2xl flex flex-col gap-8">
            <div className="flex items-start justify-between">
                <div className="flex items-center gap-4">
                    <div className="p-3 bg-primary-500/10 rounded-2xl text-primary-400">
                        {isLine ? <TrendingUp size={24} /> : <BarChart3 size={24} />}
                    </div>
                    <div>
                        <h3 className="text-white text-xl font-bold tracking-tight">
                            {formatLabel(yKey)} by {formatLabel(xKey)}
                        </h3>
                        <p className="text-slate-500 text-sm mt-0.5 font-medium">
                            Enterprise Visualization Model V5
                        </p>
                    </div>
                </div>
            </div>

            <div className="h-[400px] w-full">
                <ResponsiveContainer width="100%" height="100%">
                    {isLine ? (
                        <LineChart data={items} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                            <CartesianGrid strokeDasharray="3 3" stroke="#334155" vertical={false} opacity={0.3} />
                            <XAxis
                                dataKey={xKey}
                                stroke="#64748b"
                                fontSize={11}
                                tickLine={false}
                                axisLine={false}
                                dy={15}
                            />
                            <YAxis
                                stroke="#64748b"
                                fontSize={11}
                                tickLine={false}
                                axisLine={false}
                                tickFormatter={(val) => val.toLocaleString()}
                                dx={-10}
                            />
                            <Tooltip
                                contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #1e293b', borderRadius: '16px', color: '#f8fafc', padding: '12px', boxShadow: '0 20px 25px -5px rgb(0 0 0 / 0.5)' }}
                                itemStyle={{ color: '#0ea5e9', fontWeight: 'bold' }}
                            />
                            <Line
                                type="monotone"
                                dataKey={yKey}
                                stroke="#0ea5e9"
                                strokeWidth={4}
                                dot={{ fill: '#0ea5e9', strokeWidth: 2, r: 5 }}
                                activeDot={{ r: 8, strokeWidth: 4, stroke: '#0f172a' }}
                                animationDuration={1500}
                            />
                        </LineChart>
                    ) : (
                        <BarChart data={items} margin={{ top: 10, right: 10, left: 0, bottom: 0 }}>
                            <CartesianGrid strokeDasharray="3 3" stroke="#334155" vertical={false} opacity={0.3} />
                            <XAxis dataKey={xKey} stroke="#64748b" fontSize={11} tickLine={false} axisLine={false} dy={15} />
                            <YAxis stroke="#64748b" fontSize={11} tickLine={false} axisLine={false} tickFormatter={(val) => val.toLocaleString()} dx={-10} />
                            <Tooltip
                                contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #1e293b', borderRadius: '16px', padding: '12px' }}
                                cursor={{ fill: '#1e293b', opacity: 0.2 }}
                                itemStyle={{ color: '#38bdf8', fontWeight: 'bold' }}
                            />
                            <Bar dataKey={yKey} fill="#38bdf8" radius={[8, 8, 0, 0]} barSize={45} animationDuration={1000} />
                        </BarChart>
                    )}
                </ResponsiveContainer>
            </div>

            <div className="pt-6 border-t border-slate-800/50">
                <div className="flex items-center gap-2 p-3 bg-slate-950 rounded-2xl border border-slate-800/50">
                    <div className="p-2 bg-slate-900 rounded-lg">
                        <Code size={16} className="text-slate-400" />
                    </div>
                    <code className="text-[11px] text-primary-400 font-mono overflow-x-auto whitespace-nowrap">
                        {data.generated_sql || 'SELECT * FROM dataset'}
                    </code>
                </div>
            </div>
        </div>
    );
};

export default ChartView;

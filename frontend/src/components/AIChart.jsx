import React from "react";
import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    Tooltip,
    CartesianGrid,
    ResponsiveContainer,
    Cell
} from "recharts";

const COLORS = ['#6366f1', '#8b5cf6', '#a855f7', '#d946ef', '#ec4899', '#f43f5e'];

export default function AIChart({ chart }) {
    // ✅ SAFETY CHECKS
    if (!chart) return null;
    if (!chart.data) return (
        <div className="p-8 border border-dashed border-white/5 rounded-3xl text-center text-slate-500 font-bold uppercase text-[10px] tracking-widest">
            No chart data available
        </div>
    );
    if (!Array.isArray(chart.data)) return (
        <div className="p-8 border border-dashed border-red-500/20 rounded-3xl text-center text-red-400 font-bold uppercase text-[10px] tracking-widest">
            Invalid chart format
        </div>
    );
    if (chart.data.length === 0) return (
        <div className="p-8 border border-dashed border-white/5 rounded-3xl text-center text-slate-600 font-bold uppercase text-[10px] tracking-widest">
            Empty dataset for {chart.title || 'Chart'}
        </div>
    );

    if (chart.type === "bar") {
        return (
            <div className="w-full h-full min-h-[350px] flex flex-col mb-4">
                <div className="flex items-center gap-3 mb-6">
                    <div className="w-1.5 h-6 bg-primary-500 rounded-full" />
                    <h3 className="text-xl font-black text-white uppercase tracking-tight">{chart.title}</h3>
                </div>

                <div className="flex-1 w-full bg-slate-950/20 rounded-[2.5rem] p-6 border border-white/5 shadow-inner">
                    <ResponsiveContainer width="100%" height={300}>
                        <BarChart data={chart.data} margin={{ top: 10, right: 30, left: 0, bottom: 20 }}>
                            <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
                            <XAxis
                                dataKey={chart.xKey}
                                axisLine={false}
                                tickLine={false}
                                tick={{ fill: '#64748b', fontSize: 10, fontWeight: 'bold' }}
                                height={50}
                                interval={0}
                                angle={-15}
                                textAnchor="end"
                            />
                            <YAxis
                                axisLine={false}
                                tickLine={false}
                                tick={{ fill: '#64748b', fontSize: 10, fontWeight: 'bold' }}
                            />
                            <Tooltip
                                contentStyle={{
                                    backgroundColor: '#0f172a',
                                    border: '1px solid rgba(255,255,255,0.1)',
                                    borderRadius: '16px',
                                    boxShadow: '0 20px 25px -5px rgba(0,0,0,0.5)',
                                    padding: '12px'
                                }}
                                itemStyle={{ color: '#white', fontWeight: '900', fontSize: '14px' }}
                                cursor={{ fill: 'rgba(255,255,255,0.05)' }}
                            />
                            <Bar dataKey={chart.yKey} radius={[6, 6, 0, 0]}>
                                {chart.data.map((entry, index) => (
                                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                ))}
                            </Bar>
                        </BarChart>
                    </ResponsiveContainer>
                </div>
            </div>
        );
    }

    return (
        <div className="p-8 border border-dashed border-white/5 rounded-3xl text-center text-slate-500 font-bold uppercase text-[10px] tracking-widest">
            Unsupported chart type: {chart.type}
        </div>
    );
}

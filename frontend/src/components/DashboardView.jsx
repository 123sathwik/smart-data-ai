import React from 'react';
import {
    BarChart3,
    LineChart as LineChartIcon,
    Download,
    FileJson,
    FileText,
    Image as ImageIcon,
    Layout,
    Table as TableIcon,
    Activity,
    Zap,
    Lightbulb,
    Target,
    TrendingUp
} from 'lucide-react';
import KPI from './KPI';
import ChartView from './ChartView';
import { API_BASE } from '../config/api';

const DashboardView = ({ data }) => {
    if (!data || !data.layout) return null;

    const isAI = data.dashboard_type === 'ai_dashboard';
    const kpis = data.layout.filter(c => c.type === 'kpi');
    const charts = data.layout.filter(c => c.type.includes('chart'));
    const correlations = data.correlations || [];

    return (
        <div className="space-y-12 animate-in fade-in slide-in-from-bottom-8 duration-1000 pb-20">
            {/* Dashboard Header */}
            <div className="flex flex-col md:flex-row md:items-end justify-between gap-6 border-b border-white/5 pb-10">
                <div className="space-y-4">
                    <div className="flex items-center gap-3 text-primary-400">
                        {isAI ? <Activity size={20} /> : <Target size={20} />}
                        <span className="text-xs font-black uppercase tracking-[0.4em]">
                            {isAI ? 'Autonomous Strategic Intelligence' : 'Focused Query Analysis'}
                        </span>
                    </div>
                    <div className="flex items-center gap-4">
                        <h2 className="text-5xl font-black text-white tracking-tight leading-none">
                            {data.dashboard_title || data.title}
                        </h2>
                        {isAI && (
                            <span className="bg-primary-500/10 text-primary-400 px-3 py-1 rounded-full text-[10px] font-black border border-primary-500/20 uppercase tracking-widest">
                                AI-Optimized
                            </span>
                        )}
                    </div>
                    <p className="text-slate-400 font-medium max-w-3xl text-lg leading-relaxed">
                        {data.summary}
                    </p>
                </div>

                {/* Export Buttons */}
                <div className="flex flex-wrap gap-4 bg-slate-900/40 p-2 rounded-2xl border border-white/5 backdrop-blur-md">
                    <a
                        href={`${API_BASE}/auto-dashboard/export/pdf/${data.dashboard_id}`}
                        className="flex items-center gap-2 bg-white/5 hover:bg-white/10 border border-white/10 px-6 py-3 rounded-xl text-xs font-black transition-all group"
                    >
                        <FileText size={16} className="text-red-400 group-hover:scale-110 transition-transform" />
                        <span>EXPORT PDF</span>
                    </a>
                    <a
                        href={`${API_BASE}/auto-dashboard/export/png/${data.dashboard_id}`}
                        className="flex items-center gap-2 bg-white/5 hover:bg-white/10 border border-white/10 px-6 py-3 rounded-xl text-xs font-black transition-all group"
                    >
                        <ImageIcon size={16} className="text-emerald-400 group-hover:scale-110 transition-transform" />
                        <span>EXPORT PNG</span>
                    </a>
                    <a
                        href={`${API_BASE}/auto-dashboard/download/json/dashboard_${data.dashboard_id}.json`}
                        className="flex items-center gap-2 bg-white/5 hover:bg-white/10 border border-white/10 px-6 py-3 rounded-xl text-xs font-black transition-all group"
                    >
                        <FileJson size={16} className="text-amber-400 group-hover:scale-110 transition-transform" />
                        <span>DOWNLOAD JSON</span>
                    </a>
                </div>
            </div>

            {/* AI STRATEGIC PANEL (Conditional) */}
            {isAI && (
                <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 mb-12">
                    {/* Executive Summary */}
                    <div className="lg:col-span-8 bg-gradient-to-br from-slate-900/80 to-slate-950/80 border border-white/10 p-10 rounded-[3rem] backdrop-blur-md relative overflow-hidden group">
                        <div className="absolute -right-20 -top-20 opacity-5 group-hover:opacity-10 transition-opacity">
                            <Lightbulb size={300} />
                        </div>
                        <div className="flex items-center gap-3 mb-6">
                            <Zap className="text-primary-400" size={24} />
                            <h3 className="text-xl font-black text-white tracking-widest uppercase">Executive Intelligence Summary</h3>
                        </div>
                        <p className="text-slate-300 text-xl font-medium leading-relaxed italic pr-12">
                            "{data.summary || data.executive_summary}"
                        </p>
                    </div>

                    {/* Correlation Scorecard */}
                    <div className="lg:col-span-4 bg-primary-600/10 border border-primary-500/20 p-8 rounded-[3rem] backdrop-blur-md">
                        <h4 className="text-xs font-black text-primary-400 uppercase tracking-[0.3em] mb-6 flex items-center gap-2">
                            <TrendingUp size={14} /> Statistical Relationships
                        </h4>
                        <div className="space-y-4">
                            {correlations.map((rel, i) => (
                                <div key={i} className="bg-slate-950/50 p-4 rounded-2xl border border-white/5 flex items-center justify-between">
                                    <div className="flex flex-col">
                                        <span className="text-[10px] text-slate-500 font-black uppercase tracking-widest">Corr: {rel.col1} & {rel.col2}</span>
                                        <span className="text-sm font-bold text-white uppercase">{rel.strength === 'positive' ? 'High Growth' : 'Inverse Trend'}</span>
                                    </div>
                                    <span className={`text-lg font-black ${rel.correlation > 0 ? 'text-emerald-400' : 'text-red-400'}`}>
                                        {(rel.correlation * 100).toFixed(0)}%
                                    </span>
                                </div>
                            ))}
                            {correlations.length === 0 && (
                                <p className="text-slate-600 text-xs font-bold uppercase py-10 text-center">No significant correlations detected</p>
                            )}
                        </div>
                    </div>
                </div>
            )}

            {/* ROW 1: KPIs */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
                {kpis.map((kpi, idx) => (
                    <KPI key={idx} data={{
                        value: kpi.value,
                        label: kpi.title,
                        confidence: "high"
                    }} />
                ))}
            </div>

            {/* ROW 2 & 3: Analytical Charts */}
            <div className={`grid grid-cols-1 gap-10 ${charts.length > 1 ? 'lg:grid-cols-2' : 'lg:grid-cols-1'}`}>
                {charts.map((chart, idx) => (
                    <div key={idx} className="bg-slate-900/40 border border-white/5 p-10 rounded-[3.5rem] backdrop-blur-sm hover:border-primary-500/20 transition-all group flex flex-col h-[600px] shadow-2xl">
                        <div className="flex items-center justify-between mb-8">
                            <div className="space-y-2">
                                <h3 className="text-2xl font-black text-white group-hover:text-primary-400 transition-colors tracking-tight uppercase">
                                    {chart.title}
                                </h3>
                                <p className="text-sm text-slate-500 font-bold uppercase tracking-widest italic">
                                    {chart.description}
                                </p>
                            </div>
                            <div className="p-4 bg-slate-950 rounded-2xl text-slate-400 shadow-inner group-hover:text-primary-400 transition-colors">
                                {chart.chart_type === 'line' ? <LineChartIcon size={24} /> : <BarChart3 size={24} />}
                            </div>
                        </div>

                        <div className="flex-1 min-h-0 w-full bg-black/10 rounded-3xl p-6 border border-white/5">
                            <ChartView data={{
                                data: chart.data,
                                chart_type: chart.chart_type
                            }} />
                        </div>

                        <div className="mt-8 flex items-center gap-3">
                            <div className="h-1.5 w-1.5 rounded-full bg-primary-500 shadow-[0_0_10px_rgba(59,130,246,0.5)]" />
                            <span className="text-[10px] font-black text-slate-500 tracking-[0.2em] uppercase">SQL Synchronized Data Block</span>
                        </div>
                    </div>
                ))}
            </div>

            {/* ROW 4: Table / Data Inspector (If applicable) */}
            <div className="bg-[#020617] border border-white/5 p-10 rounded-[3.5rem] backdrop-blur-sm overflow-hidden shadow-2xl">
                <div className="flex items-center gap-3 text-slate-400 mb-8 px-2">
                    <TableIcon size={20} />
                    <h3 className="text-xl font-bold text-white tracking-tight uppercase">Raw Intelligence Inspector</h3>
                </div>
                <div className="overflow-x-auto rounded-3xl border border-white/5">
                    <div className="p-10 text-center text-slate-600 font-black italic uppercase tracking-widest text-sm py-20 bg-slate-950/40">
                        Detailed data view available in exported JSON metadata
                    </div>
                </div>
            </div>
        </div>
    );
};

export default DashboardView;

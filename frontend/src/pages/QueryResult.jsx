import React from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { ChevronLeft, BrainCircuit, BarChart3, Info, Code, Table as TableIcon, Zap, ShieldAlert, BadgeAlert, AlertTriangle } from "lucide-react";
import AIChart from "../components/AIChart";

// 🛡️ High-Fidelity Error Component
const ErrorCard = ({ message, type = "error" }) => (
    <div className={`p-12 rounded-[3.5rem] border backdrop-blur-3xl text-center space-y-6 max-w-lg shadow-2xl animate-in fade-in zoom-in duration-500 ${type === "security" ? "bg-red-500/10 border-red-500/20" : "bg-indigo-500/5 border-indigo-500/10"
        }`}>
        {type === "security" ? (
            <ShieldAlert size={64} className="mx-auto text-red-500" />
        ) : (
            <AlertTriangle size={64} className="mx-auto text-amber-500" />
        )}
        <h2 className={`text-2xl font-black uppercase tracking-tighter italic ${type === "security" ? "text-red-400" : "text-amber-400"
            }`}>
            {type === "security" ? "Security Violation" : "Analysis Exception"}
        </h2>
        <p className="text-slate-400 font-medium leading-relaxed font-sans px-4">
            {message}
        </p>
    </div>
);

export default function QueryResult() {
    const { state } = useLocation();
    const navigate = useNavigate();

    // 🛡️ CRITICAL SAFETY LAYER & STATE VALIDATION
    if (!state || !state.status) {
        return (
            <div className="min-h-screen bg-[#020617] text-slate-100 flex flex-col items-center justify-center p-6">
                <ErrorCard message="Visual intelligence session has expired. This usually happens after a direct page refresh or timeout." />
                <button
                    onClick={() => navigate('/')}
                    className="mt-8 bg-white/5 hover:bg-white/10 px-10 py-5 rounded-2xl font-black uppercase text-xs tracking-widest transition-all border border-white/5 opacity-60 hover:opacity-100 hover:scale-105"
                >
                    Return to Command Center
                </button>
            </div>
        );
    }

    // 🛡️ STATUS-BASED INTERCEPTORS
    if (state.status === "blocked") {
        return (
            <div className="min-h-screen bg-[#020617] text-slate-100 flex flex-col items-center justify-center p-6">
                <ErrorCard message={state.message || "Destructive operations are strictly prohibited by the security guard."} type="security" />
                <button onClick={() => navigate('/')} className="mt-8 px-8 py-4 rounded-xl border border-red-500/20 bg-red-500/5 text-red-200 font-black text-xs uppercase tracking-widest transition-all hover:bg-red-500/10">Back to Safe Mode</button>
            </div>
        );
    }

    if (state.status === "error" || state.status === "clarification_required") {
        return (
            <div className="min-h-screen bg-[#020617] text-slate-100 flex flex-col items-center justify-center p-6">
                <ErrorCard message={state.message || "The intelligence engine encountered a logic gap. Try refining your question."} />
                <div className="mt-12 text-[10px] font-black uppercase text-slate-600 tracking-[0.3em] text-center space-y-2 opacity-50">
                    <p>Suggested: 'Total patients by diagnosis'</p>
                    <p>Suggested: 'Trend of admission_date'</p>
                </div>
                <button onClick={() => navigate('/')} className="mt-12 px-10 py-5 rounded-2xl bg-indigo-500/10 text-indigo-300 border border-indigo-500/20 font-black uppercase text-[10px] tracking-widest transition-all hover:bg-indigo-500/20">Refine Preparation</button>
            </div>
        );
    }

    // ✅ DATA STABILIZATION LAYER
    const tableData = Array.isArray(state.data) ? state.data : [];
    const columns = Array.isArray(state.columns) ? state.columns : [];
    const insight = state.insight || "Cognitive mapping optimized for normalized data signature.";

    // Config Chart Safely
    const chart = (state.chart_type && tableData.length > 0 && columns.length >= 2) ? {
        title: "Intelligence Visualization",
        type: state.chart_type,
        xKey: columns[0],
        yKey: columns[1],
        data: tableData
    } : null;

    return (
        <div className="min-h-screen bg-[#020617] text-slate-100 p-8 selection:bg-primary-500/30 overflow-y-auto font-sans pb-40">
            {/* Visual Ambiance */}
            <div className="fixed inset-0 pointer-events-none opacity-20 z-0 overflow-hidden">
                <div className="absolute top-[-10%] right-[-10%] w-[60%] h-[60%] bg-blue-600 rounded-full blur-[200px]" />
                <div className="absolute bottom-[-10%] left-[-10%] w-[60%] h-[60%] bg-primary-600 rounded-full blur-[180px]" />
            </div>

            <div className="relative z-10 max-w-7xl mx-auto space-y-16">

                {/* Header (Glass Engine) */}
                <div className="flex items-center justify-between bg-slate-900/40 p-10 rounded-[4rem] border border-white/5 backdrop-blur-3xl shadow-2xl">
                    <button
                        onClick={() => navigate('/')}
                        className="flex items-center gap-3 bg-white/5 hover:bg-white/10 px-8 py-4 rounded-2xl font-black text-xs uppercase tracking-widest transition-all border border-white/5"
                    >
                        <ChevronLeft size={18} /> BACK
                    </button>

                    <div className="flex flex-col items-center">
                        <h1 className="text-3xl font-black italic tracking-tighter uppercase leading-none">
                            Precision <span className="text-primary-500">Analysis</span>
                        </h1>
                        <div className="flex items-center gap-2 mt-3 opacity-60">
                            <div className="w-1.5 h-1.5 rounded-full bg-primary-500 animate-ping" />
                            <span className="text-[9px] font-black uppercase tracking-[0.4em]">Stabilized Normalization Layer v2.2</span>
                        </div>
                    </div>

                    <div className="hidden lg:flex items-center gap-5 bg-white/5 px-8 py-4 rounded-2xl border border-white/5">
                        <BrainCircuit className="text-primary-400" size={24} />
                        <span className="text-[10px] font-black text-slate-400 uppercase tracking-[0.4em]">Active Sync</span>
                    </div>
                </div>

                <div className="grid grid-cols-1 lg:grid-cols-3 gap-16">

                    {/* PRIMARY ANALYSIS HUB */}
                    <div className="lg:col-span-2 space-y-16">

                        {/* EXECUTIVE KPI BRIEFING */}
                        <div className="bg-gradient-to-br from-slate-900/60 to-slate-950/80 border border-white/10 p-16 rounded-[4.5rem] backdrop-blur-3xl shadow-2xl relative overflow-hidden group">
                            <div className="absolute top-[-20%] left-[-10%] w-full h-full bg-primary-500/5 blur-[120px] pointer-events-none" />

                            <div className="flex items-center gap-5 mb-10">
                                <div className="p-4 bg-primary-500/20 rounded-[1.5rem] text-primary-400">
                                    <Zap size={24} />
                                </div>
                                <h2 className="text-[11px] font-black uppercase tracking-[0.6em] text-primary-400/80">Autonomous Cognitive Insight</h2>
                            </div>

                            <div className="whitespace-pre-wrap text-slate-200 font-bold text-xl leading-relaxed selection:bg-primary-500/40 animate-in fade-in slide-in-from-left-4 duration-1000">
                                {insight}
                            </div>
                        </div>

                        {/* DATA EVIDENCE LOG */}
                        <div className="bg-slate-900/40 border border-white/5 p-12 rounded-[5rem] backdrop-blur-xl shadow-2xl space-y-10">
                            <div className="flex items-center justify-between px-4">
                                <div className="flex items-center gap-4 text-slate-500">
                                    <TableIcon size={22} />
                                    <span className="text-[11px] font-black uppercase tracking-[0.4em]">Structured Evidence Table</span>
                                </div>
                                <div className="text-[10px] bg-black/40 px-6 py-2 rounded-full border border-white/10 text-slate-400 font-black uppercase tracking-widest transition-all hover:border-primary-500/30">
                                    {tableData.length} RESULTS SYNCED
                                </div>
                            </div>

                            <div className="overflow-x-auto max-h-[650px] overflow-y-auto custom-scrollbar-thin px-2">
                                <table className="w-full text-left border-separate border-spacing-y-3">
                                    <thead className="sticky top-0 bg-slate-900/80 backdrop-blur-2xl z-20 shadow-xl">
                                        <tr>
                                            {columns.map((col) => (
                                                <th key={col} className="px-8 py-6 text-[12px] font-black text-slate-400 uppercase tracking-widest border-b border-white/10">
                                                    {col}
                                                </th>
                                            ))}
                                        </tr>
                                    </thead>
                                    <tbody className="pt-6">
                                        {tableData.map((row, i) => (
                                            <tr key={i} className="group hover:translate-x-1 transition-all">
                                                {columns.map((col, j) => (
                                                    <td key={j} className="px-8 py-6 text-sm font-black text-slate-200 bg-white/0 group-hover:bg-primary-500/10 transition-all rounded-3xl border border-transparent group-hover:border-primary-500/20">
                                                        {typeof row[col] === 'number' ? row[col].toLocaleString() : String(row[col] || "—")}
                                                    </td>
                                                ))}
                                            </tr>
                                        ))}
                                    </tbody>
                                </table>
                            </div>
                        </div>
                    </div>

                    {/* SIDECAR NAV / VIZ */}
                    <div className="space-y-16">

                        {/* NEURAL VISUALIZATION */}
                        <div className="bg-slate-900/40 border border-white/5 p-12 rounded-[4.5rem] backdrop-blur-xl shadow-2xl space-y-10">
                            <div className="flex items-center gap-4 text-primary-400">
                                <BarChart3 size={24} />
                                <span className="text-[11px] font-black uppercase tracking-[0.4em]">Neural Mapping</span>
                            </div>

                            {chart ? (
                                <div className="min-h-[400px] animate-in fade-in duration-1000 delay-300">
                                    <AIChart chart={chart} />
                                </div>
                            ) : (
                                <div className="py-24 flex flex-col items-center justify-center border-2 border-dashed border-white/5 rounded-[4rem] text-center space-y-6 px-10 border-slate-700/20">
                                    <Zap size={48} className="text-slate-800 animate-pulse" />
                                    <p className="text-[10px] font-black uppercase text-slate-600 tracking-[0.4em] leading-loose">
                                        Viz Engine Bypass:<br />Analysis optimized for high-density tabular visibility.
                                    </p>
                                </div>
                            )}
                        </div>

                        {/* EXECUTION TRANSPARENCY */}
                        {state.generated_sql && (
                            <div className="bg-slate-950/80 border border-white/5 p-12 rounded-[4.5rem] shadow-inner space-y-8 animate-in slide-in-from-right-8 duration-700">
                                <div className="flex items-center gap-4 text-blue-500/40">
                                    <Code size={20} />
                                    <span className="text-[10px] font-black uppercase tracking-[0.5em]">Neural Execution Bypass</span>
                                </div>
                                <div className="bg-black/40 p-10 rounded-[2.5rem] border border-white/5 font-mono text-[12px] text-blue-300/60 leading-relaxed overflow-x-auto selection:bg-blue-500/20 shadow-inner">
                                    {state.generated_sql}
                                </div>
                                <div className="pt-6 border-t border-white/5 flex justify-center opacity-20">
                                    <span className="text-[8px] font-black uppercase tracking-[0.6em]">Encrypted Session Secure</span>
                                </div>
                            </div>
                        )}

                    </div>
                </div>
            </div>
        </div>
    );
}

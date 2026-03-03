import React, { useEffect, useState } from "react";
import axios from "axios";
import { useParams, useNavigate } from "react-router-dom";
import { ChevronLeft, Layout, Activity, Database, Zap, Loader2, AlertCircle } from "lucide-react";
import AIChart from "../components/AIChart";

const API = "http://127.0.0.1:8000";

export default function DashboardPage() {
    const { id } = useParams();
    const navigate = useNavigate();
    const [dashboard, setDashboard] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchDashboard = async () => {
            try {
                setLoading(true);
                const response = await axios.get(`${API}/auto-dashboard/${id}`);
                if (response.data.detail === "Dashboard not found") {
                    setError("Dashboard session expired or ID invalid.");
                } else {
                    setDashboard(response.data);
                }
            } catch (error) {
                console.error("Dashboard Fetch Error:", error);
                setError("Failed to link with intelligence server.");
            } finally {
                setLoading(false);
            }
        };

        if (id) fetchDashboard();
    }, [id]);

    if (loading) return (
        <div className="min-h-screen bg-[#020617] flex flex-col items-center justify-center gap-8">
            <Loader2 className="text-primary-500 animate-spin" size={64} />
            <p className="text-slate-500 font-black uppercase tracking-[0.4em] animate-pulse">Syncing Neural Core...</p>
        </div>
    );

    if (error) return (
        <div className="min-h-screen bg-[#020617] flex flex-col items-center justify-center p-6 text-center">
            <div className="bg-red-500/20 p-8 rounded-full text-red-400 mb-8 border border-red-500/30">
                <AlertCircle size={64} />
            </div>
            <h2 className="text-4xl font-black text-white mb-4 italic italic tracking-tighter">Connection Failed</h2>
            <p className="text-slate-400 font-medium mb-12 max-w-sm">{error}</p>
            <button
                onClick={() => navigate('/')}
                className="bg-white/5 hover:bg-white/10 px-10 py-4 rounded-2xl font-black uppercase tracking-widest text-xs border border-white/10 transition-all"
            >
                Return to Command Center
            </button>
        </div>
    );

    return (
        <div className="min-h-screen bg-[#020617] text-slate-100 p-8 selection:bg-primary-500/30 overflow-y-auto font-sans pb-32">
            {/* Dynamic Background */}
            <div className="fixed inset-0 pointer-events-none opacity-20 z-0">
                <div className="absolute top-[-20%] right-[-10%] w-[60%] h-[60%] bg-indigo-600 rounded-full blur-[180px]" />
                <div className="absolute bottom-[-10%] left-[-10%] w-[50%] h-[50%] bg-primary-600 rounded-full blur-[160px]" />
            </div>

            <div className="relative z-10 max-w-7xl mx-auto space-y-12">
                {/* Navigation & Branding Header */}
                <div className="flex items-center justify-between bg-slate-900/40 p-6 rounded-[2.5rem] border border-white/5 backdrop-blur-xl mb-16">
                    <button
                        onClick={() => navigate('/')}
                        className="flex items-center gap-3 bg-white/5 hover:bg-white/10 px-6 py-3 rounded-2xl font-black text-xs uppercase tracking-widest transition-all border border-white/5"
                    >
                        <ChevronLeft size={18} /> BACK
                    </button>

                    <div className="flex flex-col items-center">
                        <h1 className="text-2xl font-black italic tracking-tighter cursor-default">
                            SmartData <span className="text-slate-500">Analytics</span>
                        </h1>
                        <div className="flex items-center gap-2 mt-1">
                            <div className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
                            <span className="text-[10px] font-black uppercase tracking-[0.3em] text-slate-500">Live Intel Session</span>
                        </div>
                    </div>

                    <div className="hidden md:flex items-center gap-6">
                        <div className="flex flex-col items-end">
                            <span className="text-[10px] font-black text-primary-500 uppercase tracking-widest">System Status</span>
                            <span className="text-xs font-bold text-white uppercase">Optimal</span>
                        </div>
                        <div className="p-3 bg-primary-500/10 rounded-2xl border border-primary-500/20">
                            <Activity className="text-primary-500" size={20} />
                        </div>
                    </div>
                </div>

                {/* Dashboard Title Section */}
                <div className="space-y-4 mb-20">
                    <div className="flex items-center gap-3 text-primary-400">
                        <Zap size={24} className="animate-pulse" />
                        <span className="text-xs font-black uppercase tracking-[0.5em]">Autonomous Intelligence Dashboard</span>
                    </div>
                    <h2 className="text-7xl font-black text-white italic tracking-tighter leading-none mb-6">
                        Data Context <span className="text-slate-500">Overview</span>
                    </h2>
                    <p className="text-slate-400 font-medium text-xl max-w-3xl leading-relaxed">
                        Strategic visualization of the uploaded dataset structure and automated KPI tracking.
                    </p>
                </div>

                {/* KPIs Grid */}
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8 mb-20">
                    {dashboard.kpis.map((kpi, i) => (
                        <div key={i} className="bg-slate-900/60 border border-white/10 p-10 rounded-[3.5rem] backdrop-blur-md shadow-2xl hover:border-primary-500/30 transition-all group overflow-hidden relative">
                            <div className="absolute top-0 right-0 p-6 opacity-5 group-hover:opacity-20 transition-all scale-150 rotate-12">
                                <Database size={100} />
                            </div>
                            <h3 className="text-slate-500 text-xs font-black uppercase tracking-[0.4em] mb-6">{kpi.title}</h3>
                            <div className="flex items-baseline gap-2">
                                <h1 className="text-6xl font-black text-white italic tracking-tighter group-hover:text-primary-400 transition-colors">
                                    {kpi.value.toLocaleString()}
                                </h1>
                            </div>
                            <div className="mt-8 flex items-center gap-2">
                                <div className="h-1.5 w-16 bg-white/5 rounded-full overflow-hidden">
                                    <div className="h-full bg-primary-500 w-[70%]" />
                                </div>
                                <span className="text-[10px] text-slate-600 font-bold uppercase tracking-widest">Verified Metric</span>
                            </div>
                        </div>
                    ))}
                </div>

                {/* Charts Grid */}
                <div className="grid grid-cols-1 gap-12">
                    {dashboard?.charts?.map((chart, i) => (
                        <div key={i} className="bg-slate-900/40 border border-white/5 p-12 rounded-[4rem] backdrop-blur-xl shadow-2xl hover:border-primary-500/20 transition-all group">
                            <AIChart chart={chart} />

                            <div className="mt-12 flex items-center justify-between pt-8 border-t border-white/10">
                                <div className="flex items-center gap-4">
                                    <div className="w-2 h-2 rounded-full bg-primary-500 shadow-[0_0_15px_rgba(59,130,246,0.6)]" />
                                    <span className="text-[11px] font-black text-slate-500 uppercase tracking-[0.3em]">AI-Driven Distribution Engine</span>
                                </div>
                                <span className="text-[10px] text-slate-600 font-bold uppercase tracking-widest px-4 py-1.5 bg-black/20 rounded-full border border-white/5">
                                    ID: {id?.slice(0, 8)}...
                                </span>
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
}

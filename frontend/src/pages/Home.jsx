import React, { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";
import { Search, Zap, Activity } from "lucide-react";

const API = "http://127.0.0.1:8000";

export default function Home() {
    const navigate = useNavigate();
    const [query, setQuery] = useState("");
    const [loading, setLoading] = useState(false);

    const handleAutoDashboard = async () => {
        try {
            setLoading(true);
            const res = await axios.post(`${API}/auto-dashboard`);

            if (res.data.error) {
                alert(res.data.error);
                return;
            }

            navigate(`/dashboard/${res.data.dashboard_id}`);
        } catch (err) {
            console.error(err);
            alert("Please upload a dataset first.");
        } finally {
            setLoading(false);
        }
    };

    const handleQuery = async () => {
        if (!query.trim()) {
            alert("Enter a specific analytical question (e.g., 'What is the average age of recovered patients?')");
            return;
        }

        try {
            setLoading(true);
            const res = await axios.post(`${API}/query-dashboard`, { query });

            if (res.data.error) {
                alert(res.data.error);
                return;
            }

            navigate("/query-result", {
                state: res.data
            });
        } catch (err) {
            console.error(err);
            alert("Intelligence Engine Connection Error. Please verify dataset upload.");
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="min-h-screen bg-[#020617] text-slate-100 flex flex-col items-center justify-center p-6 selection:bg-primary-500/30">
            {/* Background Glow */}
            <div className="fixed inset-0 pointer-events-none overflow-hidden z-0 opacity-20">
                <div className="absolute top-[-10%] left-[-10%] w-[50%] h-[50%] bg-primary-600 rounded-full blur-[160px]" />
                <div className="absolute bottom-[-10%] right-[-10%] w-[50%] h-[50%] bg-indigo-600 rounded-full blur-[160px]" />
            </div>

            <div className="relative z-10 w-full max-w-4xl space-y-12 bg-slate-900/40 border border-white/5 p-16 rounded-[4rem] backdrop-blur-2xl shadow-2xl text-center">
                <div className="space-y-4">
                    <div className="flex justify-center mb-6">
                        <div className="p-4 bg-primary-500/10 rounded-3xl border border-primary-500/20">
                            <Activity className="text-primary-500" size={32} />
                        </div>
                    </div>
                    <h1 className="text-6xl font-black bg-gradient-to-r from-white to-slate-500 bg-clip-text text-transparent italic tracking-tighter">
                        SmartData <span className="text-slate-500">AI</span>
                    </h1>
                    <p className="text-slate-400 font-medium text-lg max-w-md mx-auto">
                        Autonomous intelligence platform for enterprise data transformation.
                    </p>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-8 pt-8">
                    {/* Autonomous Flow */}
                    <div className="p-8 bg-white/5 rounded-[3rem] border border-white/5 space-y-6 hover:border-primary-500/20 transition-all flex flex-col">
                        <div className="flex items-center gap-3 text-primary-400">
                            <Zap size={20} />
                            <span className="text-[10px] font-black uppercase tracking-[0.3em]">Autonomous Mode</span>
                        </div>
                        <h3 className="text-xl font-bold text-left">Generate Full Intelligence Dashboard</h3>
                        <p className="text-slate-500 text-sm text-left">Automatically detect KPIs and distributions from your latest dataset.</p>
                        <button
                            onClick={handleAutoDashboard}
                            disabled={loading}
                            className="w-full bg-primary-600 hover:bg-primary-500 disabled:opacity-50 text-white font-black py-5 rounded-2xl transition-all shadow-xl shadow-primary-500/10 active:scale-95 uppercase tracking-widest text-xs"
                        >
                            {loading ? "Processing..." : "Launch AI Dashboard"}
                        </button>
                    </div>

                    {/* Query Flow */}
                    <div className="p-8 bg-white/5 rounded-[3rem] border border-white/5 space-y-6 hover:border-indigo-500/20 transition-all flex flex-col">
                        <div className="flex items-center gap-3 text-indigo-400">
                            <Search size={20} />
                            <span className="text-[10px] font-black uppercase tracking-[0.3em]">Query Mode</span>
                        </div>
                        <div className="space-y-4 text-left">
                            <h3 className="text-xl font-bold">Ask Specific Questions</h3>
                            <div className="relative">
                                <input
                                    type="text"
                                    value={query}
                                    onChange={(e) => setQuery(e.target.value)}
                                    placeholder="Recovery rate by gender..."
                                    className="w-full bg-slate-950/50 border border-white/5 rounded-2xl p-4 text-sm focus:outline-none focus:border-indigo-500/50 transition-all"
                                />
                            </div>
                        </div>
                        <button
                            onClick={handleQuery}
                            disabled={loading}
                            className="w-full bg-indigo-600 hover:bg-indigo-500 disabled:opacity-50 text-white font-black py-5 rounded-2xl transition-all shadow-xl shadow-indigo-500/10 active:scale-95 uppercase tracking-widest text-xs"
                        >
                            {loading ? "Analyzing..." : "Analyze Query"}
                        </button>
                    </div>
                </div>

                <div className="flex items-center justify-center gap-4 text-slate-600 font-bold uppercase tracking-[0.3em] text-[10px] pt-8">
                    <div className="h-px w-8 bg-white/5" />
                    <span>Enterprise Grade v8.4 Intelligence</span>
                    <div className="h-px w-8 bg-white/5" />
                </div>
            </div>
        </div>
    );
}

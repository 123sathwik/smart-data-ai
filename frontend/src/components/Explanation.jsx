import React from 'react';
import { MessageSquare, Clock, ShieldCheck, Sparkles } from 'lucide-react';

const Explanation = ({ data }) => {
    return (
        <div className="bg-slate-900 border border-slate-800 p-8 rounded-3xl shadow-2xl flex flex-col gap-6 relative overflow-hidden group">
            <div className="absolute top-0 right-0 p-6 opacity-10 group-hover:opacity-20 transition-opacity">
                <MessageSquare size={100} className="text-indigo-400" />
            </div>

            <div className="flex items-center gap-3">
                <div className="bg-indigo-500/20 p-2 rounded-lg">
                    <Sparkles size={20} className="text-indigo-400" />
                </div>
                <h3 className="text-white text-xl font-semibold">AI Insights & Explanation</h3>
            </div>

            <div className="text-slate-300 leading-relaxed text-lg whitespace-pre-wrap">
                {data.answer}
            </div>

            <div className="flex items-center gap-6 text-sm mt-4">
                <div className="flex items-center gap-1.5 text-indigo-400 bg-indigo-400/10 px-3 py-1 rounded-full border border-indigo-400/20">
                    <ShieldCheck size={14} />
                    <span className="font-medium capitalize">{data.confidence.replace(/_/g, ' ')}</span>
                </div>
                <div className="flex items-center gap-1.5 text-slate-500">
                    <Clock size={14} />
                    <span>{data.execution_time_ms}ms</span>
                </div>
            </div>
        </div>
    );
};

export default Explanation;

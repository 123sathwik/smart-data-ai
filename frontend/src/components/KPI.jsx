import React from 'react';
import { TrendingUp, Clock, ShieldCheck, Activity } from 'lucide-react';
import { formatLabel } from '../utils/labelFormatter';

const KPI = ({ data }) => {
    const displayLabel = data.label ? formatLabel(data.label) : 'Count';

    return (
        <div className="bg-slate-900 border border-slate-800 p-8 rounded-3xl shadow-2xl hover:border-primary-500/30 transition-all group relative overflow-hidden">
            {/* Background visual element */}
            <div className="absolute top-0 right-0 p-4 opacity-5 group-hover:opacity-10 transition-opacity pointer-events-none">
                <Activity size={120} className="text-primary-400" />
            </div>

            <div className="flex items-center gap-3 mb-4">
                <div className="p-2 bg-primary-500/10 rounded-lg text-primary-400">
                    <TrendingUp size={20} />
                </div>
                <h3 className="text-slate-400 text-lg font-medium">{displayLabel}</h3>
            </div>

            <div className="flex items-baseline gap-4 mb-2">
                <span className="text-6xl font-black bg-gradient-to-r from-white to-slate-500 bg-clip-text text-transparent tracking-tight">
                    {typeof data.value === 'number' ? data.value.toLocaleString() : data.value}
                </span>
            </div>

            <p className="text-slate-500 text-sm mb-6 flex items-center gap-2">
                <span className="w-1.5 h-1.5 rounded-full bg-emerald-500"></span>
                AI-Calculated Metric
            </p>

            <div className="flex items-center gap-4 text-xs">
                <div className="flex items-center gap-1.5 text-emerald-400 bg-emerald-400/5 px-3 py-1.5 rounded-full border border-emerald-400/10">
                    <ShieldCheck size={14} />
                    <span className="font-bold uppercase tracking-wider">{data.confidence?.replace(/_/g, ' ') || 'High'}</span>
                </div>
            </div>
        </div>
    );
};

export default KPI;

import React from 'react';
import { Fingerprint, Clock, ShieldCheck, Database } from 'lucide-react';

const safeText = (value, fallback = "N/A") => {
    if (!value) return fallback;
    return String(value);
};

const ResultMeta = ({ data }) => {
    if (!data) return null;

    return (
        <div className="mt-8 pt-6 border-t border-slate-800 flex flex-wrap gap-4 text-[10px] sm:text-xs">
            <div className="flex items-center gap-2 bg-slate-900/50 px-3 py-1.5 rounded-full border border-slate-800 text-slate-500">
                <Fingerprint size={12} className="text-primary-400" />
                <span className="font-mono">{safeText(data?.request_id)}</span>
            </div>

            <div className="flex items-center gap-2 bg-slate-900/50 px-3 py-1.5 rounded-full border border-slate-800 text-slate-500">
                <Clock size={12} className="text-amber-400" />
                <span>{data?.execution_time_ms ? `${data.execution_time_ms} ms` : "—"}</span>
            </div>

            <div className="flex items-center gap-2 bg-slate-900/50 px-3 py-1.5 rounded-full border border-slate-800 text-slate-500">
                <ShieldCheck size={12} className="text-emerald-400" />
                <span className="capitalize">{safeText(data?.confidence).replaceAll("_", " ")}</span>
            </div>

            <div className="flex items-center gap-2 bg-slate-900/50 px-3 py-1.5 rounded-full border border-slate-800 text-slate-500">
                <Database size={12} className="text-indigo-400" />
                <span className="capitalize">{safeText(data?.mode).replaceAll("_", " ")}</span>
            </div>
        </div>
    );
};

export default ResultMeta;

import React from 'react';
import { BrainCircuit, ArrowRight, ShieldCheck } from 'lucide-react';

const InstructionCard = ({ data }) => {
    return (
        <div className="bg-slate-900 border border-slate-800 p-8 rounded-3xl shadow-2xl border-l-4 border-l-amber-500 transition-all">
            <div className="flex items-center gap-4 mb-6">
                <div className="bg-amber-500/20 p-3 rounded-2xl">
                    <BrainCircuit size={28} className="text-amber-400" />
                </div>
                <div>
                    <h3 className="text-white text-xl font-semibold">Predictive Action Required</h3>
                    <p className="text-slate-500 text-sm italic">ML Strategy Detected</p>
                </div>
            </div>

            <div className="bg-slate-950 p-6 rounded-2xl border border-slate-800 mb-6">
                <p className="text-slate-300 leading-relaxed font-medium">
                    {data.answer}
                </p>
            </div>

            <div className="flex items-center justify-between">
                <div className="flex items-center gap-6 text-sm">
                    <div className="flex items-center gap-1.5 text-amber-400 bg-amber-400/10 px-3 py-1 rounded-full border border-amber-400/20">
                        <ShieldCheck size={14} />
                        <span className="font-medium capitalize">{data.confidence.replace(/_/g, ' ')}</span>
                    </div>
                </div>

                <button className="flex items-center gap-2 text-amber-400 hover:text-amber-300 font-semibold transition-colors">
                    <span>Go to Predict Endpoint</span>
                    <ArrowRight size={18} />
                </button>
            </div>
        </div>
    );
};

export default InstructionCard;

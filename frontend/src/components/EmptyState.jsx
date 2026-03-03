import React from 'react';
import { SearchX, RefreshCcw } from 'lucide-react';

const EmptyState = ({ message, onClear }) => {
    return (
        <div className="bg-slate-900/50 border border-dashed border-slate-800 p-16 rounded-[3rem] flex flex-col items-center text-center animate-in fade-in zoom-in-95 duration-500">
            <div className="p-6 bg-slate-950 rounded-full text-slate-700 mb-6">
                <SearchX size={48} />
            </div>

            <h3 className="text-2xl font-bold text-slate-300 mb-3">No Results Found</h3>
            <p className="text-slate-500 max-w-sm mb-8 leading-relaxed">
                {message || "We couldn't find any data matching your query. Try rephrasing your question or checking your dataset."}
            </p>

            {onClear && (
                <button
                    onClick={onClear}
                    className="flex items-center gap-2 text-primary-400 hover:text-primary-300 font-bold text-sm uppercase tracking-widest transition-colors"
                >
                    <RefreshCcw size={16} />
                    <span>Clear Filters</span>
                </button>
            )}
        </div>
    );
};

export default EmptyState;

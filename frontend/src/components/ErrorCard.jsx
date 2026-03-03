import React from 'react';
import { AlertTriangle, RefreshCw, ServerOff } from 'lucide-react';

export default function ErrorCard({ message, onRetry }) {
    const isBackendDown = typeof message === 'string' &&
        (message.toLowerCase().includes('network error') || message.toLowerCase().includes('failed to fetch'));

    const safeMessage =
        typeof message === "string"
            ? message
            : JSON.stringify(message, null, 2);

    return (
        <div className="bg-red-500/10 border border-red-500 rounded-3xl p-8 flex flex-col items-center text-center gap-6 animate-in fade-in zoom-in-95">
            <div className="bg-red-500/20 p-4 rounded-full text-red-400">
                {isBackendDown ? <ServerOff size={40} /> : <AlertTriangle size={40} />}
            </div>

            <div className="max-w-md">
                <h3 className="text-xl font-bold text-white mb-2">
                    {isBackendDown ? 'Backend Server Unreachable' : 'System Error'}
                </h3>

                <pre className="text-sm text-red-400/80 whitespace-pre-wrap font-mono bg-black/20 p-4 rounded-xl border border-white/5 text-left overflow-auto max-h-40">
                    {safeMessage}
                </pre>

                {isBackendDown && (
                    <p className="text-slate-500 text-xs mt-4 font-bold uppercase tracking-widest">
                        Check local server at http://127.0.0.1:8000
                    </p>
                )}
            </div>

            {onRetry && (
                <button
                    onClick={onRetry}
                    className="flex items-center gap-2 bg-red-500 hover:bg-red-600 text-white px-8 py-3 rounded-2xl transition-all font-bold shadow-lg shadow-red-500/20 hover:scale-105 active:scale-95"
                >
                    <RefreshCw size={20} />
                    <span>Retry Operation</span>
                </button>
            )}
        </div>
    );
}

import React from 'react';

const LoadingSpinner = () => {
    return (
        <div className="flex flex-col items-center justify-center py-20 animate-in fade-in duration-700">
            <div className="relative">
                <div className="w-16 h-16 border-4 border-primary-500/20 rounded-full"></div>
                <div className="w-16 h-16 border-4 border-primary-500 border-t-transparent rounded-full animate-spin absolute top-0 left-0"></div>
                <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2">
                    <div className="w-2 h-2 bg-primary-400 rounded-full animate-pulse"></div>
                </div>
            </div>
            <p className="mt-6 text-slate-400 font-medium tracking-wide animate-pulse">
                AI is analyzing your dataset...
            </p>
        </div>
    );
};

export default LoadingSpinner;

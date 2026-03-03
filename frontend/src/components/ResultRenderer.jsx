import React from 'react';
import KPI from './KPI';
import ChartView from './ChartView';
import Explanation from './Explanation';
import InstructionCard from './InstructionCard';
import ResultMeta from './ResultMeta';
import EmptyState from './EmptyState';
import ErrorCard from './ErrorCard';
import DashboardView from './DashboardView';
import { AlertCircle } from 'lucide-react';

const ResultRenderer = ({ result }) => {
    if (!result) return null;

    const renderContent = () => {
        // Determine which component to render based on backend 'mode' or 'type'
        // Check for empty results first
        if (result.type === 'empty' || (result.results && result.results.length === 0)) {
            return <EmptyState message={result.answer} />;
        }

        if (result?.mode === 'error') {
            return <ErrorCard message={result.message} />;
        }

        switch (result.mode) {
            case 'sql_kpi':
                return <KPI data={result} />;
            case 'sql_chart':
                return <ChartView data={result} />;
            case 'dashboard':
                return <DashboardView data={result} />;
            case 'llm':
                return <Explanation data={result} />;
            case 'ml':
                return <InstructionCard data={result} />;
            case 'sql': // Raw table fallback
                return (
                    <div className="bg-slate-900 border border-slate-800 p-6 rounded-3xl overflow-hidden shadow-2xl">
                        <div className="flex items-center justify-between mb-6">
                            <h3 className="text-white font-semibold">Data Table Result</h3>
                            <span className="text-xs text-slate-500 bg-slate-800 px-3 py-1 rounded-full">
                                {result.results?.length || 0} rows
                            </span>
                        </div>
                        <div className="overflow-x-auto max-h-[400px]">
                            <table className="w-full text-left text-sm border-collapse">
                                <thead className="sticky top-0 bg-slate-800">
                                    <tr>
                                        {result.results?.length > 0 && Object.keys(result.results[0]).map(key => (
                                            <th key={key} className="px-4 py-3 text-slate-400 font-medium uppercase tracking-wider border-b border-slate-700">{key}</th>
                                        ))}
                                    </tr>
                                </thead>
                                <tbody className="divide-y divide-slate-800">
                                    {result.results?.map((row, i) => (
                                        <tr key={i} className="hover:bg-slate-800/50 transition-colors">
                                            {Object.values(row).map((val, j) => (
                                                <td key={j} className="px-4 py-3 text-slate-300 whitespace-nowrap">{val}</td>
                                            ))}
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    </div>
                );
            default:
                return (
                    <div className="p-8 bg-slate-900 border border-slate-800 rounded-3xl text-center">
                        <AlertCircle className="mx-auto mb-4 text-slate-500" size={40} />
                        <p className="text-slate-400 font-medium">Unrecognized response format: {result.mode}</p>
                    </div>
                );
        }
    };

    return (
        <div className="w-full animate-in fade-in slide-in-from-bottom-4 duration-700">
            {renderContent()}
            <ResultMeta data={result} />
        </div>
    );
};

export default ResultRenderer;

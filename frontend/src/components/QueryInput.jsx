import React, { useState } from 'react';
import { Search, Loader2 } from 'lucide-react';

const QueryInput = ({ onQuery, isLoading }) => {
    const [question, setQuestion] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (question.trim() && !isLoading) {
            onQuery(question);
        }
    };

    return (
        <div className="w-full max-w-4xl mx-auto mb-8">
            <form onSubmit={handleSubmit} className="relative group">
                <input
                    type="text"
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    placeholder="Ask your data anything (e.g., 'Trend of glucose level over time')"
                    className="w-full bg-slate-900 border border-slate-700 text-slate-100 pl-12 pr-28 py-4 rounded-2xl focus:outline-none focus:ring-2 focus:ring-primary-500 transition-all group-hover:border-slate-600 shadow-xl placeholder:text-slate-500"
                    disabled={isLoading}
                />
                <div className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-500 group-focus-within:text-primary-400 transition-colors">
                    <Search size={22} />
                </div>
                <button
                    type="submit"
                    disabled={isLoading || !question.trim()}
                    className="absolute right-2 top-1/2 -translate-y-1/2 bg-primary-600 hover:bg-primary-500 disabled:bg-slate-800 disabled:text-slate-600 text-white px-6 py-2 rounded-xl transition-all font-medium flex items-center gap-2"
                >
                    {isLoading ? (
                        <>
                            <Loader2 className="animate-spin" size={18} />
                            <span>Analyzing</span>
                        </>
                    ) : (
                        <span>Search</span>
                    )}
                </button>
            </form>
        </div>
    );
};

export default QueryInput;

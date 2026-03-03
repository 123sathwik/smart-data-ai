import React from 'react';
import { Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import DashboardPage from './pages/DashboardPage';
import QueryResult from './pages/QueryResult';

const App = () => {
    return (
        <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/dashboard/:id" element={<DashboardPage />} />
            <Route path="/query-result" element={<QueryResult />} />
        </Routes>
    );
};

export default App;

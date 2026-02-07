import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Loader2, CheckCircle2, AlertCircle, Building2, Briefcase } from 'lucide-react';
import { motion } from 'framer-motion';
import axios from 'axios';

function ProgressView() {
    const { crawlId } = useParams();
    const navigate = useNavigate();
    const [status, setStatus] = useState(null);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchStatus = async () => {
            try {
                const response = await axios.get(`http://localhost:8828/crawl/status/${crawlId}`);
                setStatus(response.data);

                if (response.data.status === 'completed') {
                    setTimeout(() => navigate(`/results/${crawlId}`), 1500);
                }
            } catch (err) {
                console.error("Error fetching status:", err);
                setError("Failed to track progress.");
            }
        };

        const interval = setInterval(fetchStatus, 2000);
        fetchStatus(); // Initial fetch

        return () => clearInterval(interval);
    }, [crawlId, navigate]);

    if (error) {
        return (
            <div className="flex flex-col items-center justify-center min-h-[60vh]">
                <AlertCircle className="w-16 h-16 text-red-500 mb-4" />
                <h2 className="text-2xl font-bold">{error}</h2>
                <button onClick={() => navigate('/search')} className="mt-4 primary-button">Try Again</button>
            </div>
        );
    }

    return (
        <div className="flex flex-col items-center justify-center min-h-[70vh]">
            <motion.div
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                className="glass-card w-full max-w-md text-center"
            >
                <div className="relative mb-8 flex justify-center">
                    <Loader2 className="w-24 h-24 text-indigo-500 animate-spin" />
                    {status?.status === 'completed' && (
                        <CheckCircle2 className="w-24 h-24 text-green-500 absolute top-0" />
                    )}
                </div>

                <h2 className="text-3xl font-bold mb-2">
                    {status?.status === 'completed' ? 'Discovery Complete!' : 'Discovering Opportunities...'}
                </h2>
                <p className="text-gray-400 mb-8 capitalize">{status?.status || 'Starting'}</p>

                <div className="grid grid-cols-2 gap-4">
                    <StatBox
                        icon={<Building2 className="w-5 h-5 text-blue-400" />}
                        label="Companies"
                        value={status?.companies_scanned || 0}
                    />
                    <StatBox
                        icon={<Briefcase className="w-5 h-5 text-green-400" />}
                        label="Jobs Found"
                        value={status?.jobs_found || 0}
                    />
                </div>

                {status?.status === 'completed' && (
                    <motion.div
                        initial={{ opacity: 0, y: 10 }}
                        animate={{ opacity: 1, y: 0 }}
                        className="mt-8 text-indigo-400 font-medium"
                    >
                        Redirecting to results...
                    </motion.div>
                )}
            </motion.div>
        </div>
    );
}

function StatBox({ icon, label, value }) {
    return (
        <div className="bg-white/5 rounded-12 p-4 border border-white/10">
            <div className="flex items-center gap-2 text-gray-400 mb-1 text-sm">
                {icon}
                {label}
            </div>
            <div className="text-2xl font-bold">{value}</div>
        </div>
    );
}

export default ProgressView;

import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { ExternalLink, Download, ArrowLeft, Filter, Search } from 'lucide-react';
import { motion } from 'framer-motion';
import axios from 'axios';

function ResultsView() {
    const { crawlId } = useParams();
    const navigate = useNavigate();
    const [results, setResults] = useState([]);
    const [loading, setLoading] = useState(true);
    const [searchTerm, setSearchTerm] = useState("");

    useEffect(() => {
        const fetchResults = async () => {
            try {
                const response = await axios.get(`http://localhost:8828/crawl/results/${crawlId}`);
                setResults(response.data);
            } catch (err) {
                console.error("Error fetching results:", err);
            } finally {
                setLoading(false);
            }
        };
        fetchResults();
    }, [crawlId]);

    const filteredResults = results.filter(job =>
        job.company.toLowerCase().includes(searchTerm.toLowerCase()) ||
        job.job_title.toLowerCase().includes(searchTerm.toLowerCase()) ||
        job.location.toLowerCase().includes(searchTerm.toLowerCase())
    );

    const exportToCSV = () => {
        const headers = ["Company", "Website", "Job Title", "Location", "Match Score", "Job Link"];
        const rows = filteredResults.map(r => [
            r.company, r.website, r.job_title, r.location, r.match_score, r.job_link
        ]);

        const csvContent = "data:text/csv;charset=utf-8,"
            + headers.join(",") + "\n"
            + rows.map(e => e.join(",")).join("\n");

        const encodedUri = encodeURI(csvContent);
        const link = document.createElement("a");
        link.setAttribute("href", encodedUri);
        link.setAttribute("download", `job_results_${crawlId}.csv`);
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
    };

    return (
        <div className="py-8 max-w-6xl mx-auto text-left">
            <div className="flex justify-between items-center mb-8">
                <button
                    onClick={() => navigate('/search')}
                    className="flex items-center gap-2 text-gray-400 hover:text-white transition-colors"
                >
                    <ArrowLeft className="w-5 h-5" />
                    Back to Search
                </button>
                <div className="flex gap-4">
                    <div className="relative">
                        <Search className="w-5 h-5 absolute left-3 top-1/2 -translate-y-1/2 text-gray-500" />
                        <input
                            type="text"
                            placeholder="Filter results..."
                            className="input-field mb-0 pl-10 w-64"
                            value={searchTerm}
                            onChange={(e) => setSearchTerm(e.target.value)}
                        />
                    </div>
                    <button
                        onClick={exportToCSV}
                        className="primary-button flex items-center gap-2"
                    >
                        <Download className="w-4 h-4" />
                        Export CSV
                    </button>
                </div>
            </div>

            <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="glass-card p-0 overflow-hidden"
            >
                <table className="w-full text-left border-collapse">
                    <thead>
                        <tr className="bg-white/5 border-b border-white/10">
                            <th className="p-4 font-semibold text-gray-400">Company</th>
                            <th className="p-4 font-semibold text-gray-400">Job Title</th>
                            <th className="p-4 font-semibold text-gray-400">Location</th>
                            <th className="p-4 font-semibold text-gray-400 text-center">Score</th>
                            <th className="p-4 font-semibold text-gray-400 text-right">Action</th>
                        </tr>
                    </thead>
                    <tbody>
                        {loading ? (
                            <tr><td colSpan="5" className="p-8 text-center text-gray-500">Loading results...</td></tr>
                        ) : filteredResults.length === 0 ? (
                            <tr><td colSpan="5" className="p-8 text-center text-gray-500">No matching jobs found.</td></tr>
                        ) : filteredResults.map((job, idx) => (
                            <tr key={idx} className="border-b border-white/5 hover:bg-white/5 transition-colors">
                                <td className="p-4">
                                    <div className="font-bold">{job.company}</div>
                                    <div className="text-xs text-gray-500">{job.website}</div>
                                </td>
                                <td className="p-4 font-medium">{job.job_title}</td>
                                <td className="p-4 text-gray-400">{job.location}</td>
                                <td className="p-4 text-center">
                                    <span className={`badge ${job.match_score >= 5 ? 'bg-green-500/20 text-green-400 border-green-500/30' : ''}`}>
                                        {job.match_score}
                                    </span>
                                </td>
                                <td className="p-4 text-right">
                                    <a
                                        href={job.job_link}
                                        target="_blank"
                                        rel="noopener noreferrer"
                                        className="inline-flex items-center gap-1 text-indigo-400 hover:text-indigo-300 transition-colors font-medium"
                                    >
                                        View Job
                                        <ExternalLink className="w-4 h-4" />
                                    </a>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </motion.div>
        </div>
    );
}

export default ResultsView;

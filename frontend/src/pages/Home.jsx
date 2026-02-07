import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Search, Globe, ShieldCheck, Zap } from 'lucide-react';
import { motion } from 'framer-motion';

function Home() {
    const navigate = useNavigate();

    return (
        <div className="flex flex-col items-center justify-center min-h-[80vh]">
            <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.8 }}
                className="max-w-3xl text-center"
            >
                <h1 className="text-6xl font-black mb-6">
                    Career Opportunity Discovery Engine
                </h1>
                <p className="text-xl text-gray-400 mb-10 leading-relaxed">
                    Find AI and Tech jobs directly from official company websites.
                    Zero aggregators. Zero junk. Zero duplicates.
                </p>

                <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-12">
                    <FeatureCard
                        icon={<Globe className="w-6 h-6 text-indigo-400" />}
                        title="Official Sites"
                        description="Exclusively crawls company career pages."
                    />
                    <FeatureCard
                        icon={<ShieldCheck className="w-6 h-6 text-purple-400" />}
                        title="Verified Links"
                        description="No fake listings or third-party platforms."
                    />
                    <FeatureCard
                        icon={<Zap className="w-6 h-6 text-pink-400" />}
                        title="AI Matching"
                        description="Intelligent role and skillset matching."
                    />
                </div>

                <button
                    onClick={() => navigate('/search')}
                    className="primary-button text-lg px-8 py-4 flex items-center gap-2 mx-auto"
                >
                    <Search className="w-5 h-5" />
                    Start Discovery
                </button>
            </motion.div>
        </div>
    );
}

function FeatureCard({ icon, title, description }) {
    return (
        <div className="glass-card p-6 text-left">
            <div className="mb-4">{icon}</div>
            <h3 className="text-lg font-bold mb-2">{title}</h3>
            <p className="text-sm text-gray-400">{description}</p>
        </div>
    );
}

export default Home;

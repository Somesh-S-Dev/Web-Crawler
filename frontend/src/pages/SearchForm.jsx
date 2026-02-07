import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { X, Plus, ChevronRight } from 'lucide-react';
import { motion } from 'framer-motion';
import axios from 'axios';

function SearchForm() {
    const navigate = useNavigate();
    const [skills, setSkills] = useState([]);
    const [roles, setRoles] = useState([]);
    const [locations, setLocations] = useState([]);

    const [currentSkill, setCurrentSkill] = useState("");
    const [currentRole, setCurrentRole] = useState("");
    const [currentLocation, setCurrentLocation] = useState("");

    const handleStartCrawl = async () => {
        try {
            const response = await axios.post('http://localhost:8828/crawl/jobs', {
                skills,
                roles,
                locations,
                companies_source: "google_maps",
                max_companies: 50
            });
            navigate(`/progress/${response.data.crawl_id}`);
        } catch (error) {
            console.error("Error starting crawl:", error);  
            alert("Failed to start discovery. Is the backend running?");
        }
    };

    const addTag = (list, setList, value, setValue) => {
        if (value && !list.includes(value)) {
            setList([...list, value]);
            setValue("");
        }
    };

    const removeTag = (list, setList, tag) => {
        setList(list.filter(t => t !== tag));
    };

    return (
        <div className="flex flex-col items-center py-12">
            <motion.div
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
                className="glass-card w-full max-w-2xl text-left"
            >
                <h2 className="text-3xl font-bold mb-8 text-center">Customize Your Search</h2>

                <TagInput
                    label="Skillset"
                    tags={skills}
                    onAdd={() => addTag(skills, setSkills, currentSkill, setCurrentSkill)}
                    onRemove={(tag) => removeTag(skills, setSkills, tag)}
                    value={currentSkill}
                    onChange={setCurrentSkill}
                    placeholder="e.g. React, PyTorch, SQL"
                />

                <TagInput
                    label="Target Roles"
                    tags={roles}
                    onAdd={() => addTag(roles, setRoles, currentRole, setCurrentRole)}
                    onRemove={(tag) => removeTag(roles, setRoles, tag)}
                    value={currentRole}
                    onChange={setCurrentRole}
                    placeholder="e.g. Frontend Engineer, Product Manager"
                />

                <TagInput
                    label="Locations"
                    tags={locations}
                    onAdd={() => addTag(locations, setLocations, currentLocation, setCurrentLocation)}
                    onRemove={(tag) => removeTag(locations, setLocations, tag)}
                    value={currentLocation}
                    onChange={setCurrentLocation}
                    placeholder="e.g. Bangalore, London, Remote"
                />

                <div className="mt-12 flex justify-end">
                    <button
                        onClick={handleStartCrawl}
                        className="primary-button flex items-center gap-2 text-lg px-8"
                    >
                        Launch Discovery
                        <ChevronRight className="w-5 h-5" />
                    </button>
                </div>
            </motion.div>
        </div>
    );
}

function TagInput({ label, tags, onAdd, onRemove, value, onChange, placeholder }) {
    return (
        <div className="mb-8">
            <label className="block text-sm font-semibold text-gray-400 mb-3">{label}</label>
            <div className="flex flex-wrap gap-2 mb-3">
                {tags.map(tag => (
                    <span key={tag} className="badge flex items-center gap-1 py-1.5 px-3">
                        {tag}
                        <X
                            className="w-3 h-3 cursor-pointer hover:text-white"
                            onClick={() => onRemove(tag)}
                        />
                    </span>
                ))}
            </div>
            <div className="flex gap-2">
                <input
                    type="text"
                    value={value}
                    onChange={(e) => onChange(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && onAdd()}
                    placeholder={placeholder}
                    className="input-field mb-0 flex-1"
                />
                <button
                    onClick={onAdd}
                    className="p-3 rounded-8 bg-white/10 hover:bg-white/20 transition-colors"
                >
                    <Plus className="w-5 h-5" />
                </button>
            </div>
        </div>
    );
}

export default SearchForm;

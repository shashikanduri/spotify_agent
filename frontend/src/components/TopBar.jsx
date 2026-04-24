import React from "react";
import { FaSignOutAlt } from "react-icons/fa";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import axios from "axios";
import styles from "./TopBar.module.css";

const TopBar = () => {
    const { logout } = useAuth();
    const navigate = useNavigate();

    async function handleLogout() {
        logout();
        try {
            await axios.get(`${import.meta.env.VITE_APP_API_URI}/logout`);
        } catch (e) {
            console.error("Logout failed", e);
        }
        navigate("/");
    }

    return (
        <div className={styles.topbar}>
            <button onClick={handleLogout} className={styles.logout}>
                <FaSignOutAlt /> Sign out
            </button>
        </div>
    );
};

export default TopBar;

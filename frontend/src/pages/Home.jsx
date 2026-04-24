import { useEffect, useState } from "react";
import axios from "axios";
import { Navigate } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import styles from "./Home.module.css";

axios.defaults.withCredentials = true;


const Home = () => {

  const { auth } = useAuth();

  async function handleSubmit(e) {

    // take user to spotify auth page 
    const response = await axios.get(`${import.meta.env.VITE_APP_API_URI}/authorize`);
    if (response.status !== 200) {
      console.log(response);
    }
    else {
      window.location = response.data?.url;
    }
  }


  if (auth?.isAuthenticated) return <Navigate to="/app" />;

  return (
    <section className={styles.section}>
      <div className={styles.hero}>
        <h1 className={styles.title}>
          Your Music, <span className={styles.highlight}>Reimagined</span>.
        </h1>
        <p className={styles.description}>
          Unlock powerful insights into your Spotify playlists with AI.
          Discover trends, analyze your taste, and experience music in a whole new way.
        </p>
        <button
          className={styles.button}
          onClick={handleSubmit}
        >
          Connect with Spotify
        </button>
      </div>
    </section>
  );
};

export default Home;

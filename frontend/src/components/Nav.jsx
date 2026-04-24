import React from "react";
import styles from "./Nav.module.css";

const Nav = () => {
  return (
    <nav className={styles.nav}>
      <div className={styles.logo}>
        <span>Spotify Agent</span>
      </div>
      {/* Add links if needed, currently empty as per original design mostly */}
    </nav>
  );
};

export default Nav;

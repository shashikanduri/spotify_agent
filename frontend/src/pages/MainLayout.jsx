import { Outlet } from "react-router-dom";
import Header from "../components/Header.jsx";
import Footer from "../components/Footer.jsx";
import styles from "./MainLayout.module.css";

const MainLayout = () => {
  return (
    <main className={styles.main}>
      <Header />
      <div className={styles.content}>
        <Outlet />
      </div>
      <Footer />
    </main>
  );
};

export default MainLayout;

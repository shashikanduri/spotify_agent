import { Navigate, Outlet } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import TopBar from "../components/TopBar";
import styles from "./AppLayout.module.css";

function AppLayout() {
  const { auth } = useAuth();

  if (!auth.isAuthenticated) {
    return <Navigate to="/" />
  }

  return (
    <div className={styles.container}>
      <TopBar />
      <main className={styles.content}>
        <Outlet />
      </main>
    </div>
  );
}

export default AppLayout;

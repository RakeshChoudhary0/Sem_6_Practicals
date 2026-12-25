import React, { useContext } from "react";
import { AuthContext } from "./Context/AuthContext";

function App() {
  const { theme } = useContext(AuthContext);
  console.log(theme);

  return (
    <div
      style={{
        backgroundColor: theme === "light" ? "white" : "black",
        color: theme === "light" ? "black" : "white",
      }}
    >
      App
    </div>
  );
}

export default App;

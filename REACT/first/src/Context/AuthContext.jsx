import { createContext, useContext, useState } from "react";

export const AuthContext = createContext();

export function AuthContextProvider({ children }) {
  const [theme, setTheme] = useState("light");

  return (
    <AuthContext.Provider value={{ theme }}>{children}</AuthContext.Provider>
  );
}

// export const useAuth = () => useContext(AuthContext);

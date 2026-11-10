import { createContext } from "react";

export interface User {
    email: string,
    first_names: string,
    last_names: string,
    is_active: boolean,
    configuration: string,
    last_login: string,
}

export const AuthContext =  createContext<{
    user: User | null,
    login: (username: string, password: string) => Promise<boolean>,
    logout: () => Promise<boolean>,
} | null>(null);

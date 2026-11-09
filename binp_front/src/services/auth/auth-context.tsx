import { createContext } from "react";

export interface User {
    id: number,
    email: string,
    full_name: string,
}

export const AuthContext =  createContext<{
    user: User | null,
    login: (username: string, password: string) => Promise<boolean>;
} | null>(null);

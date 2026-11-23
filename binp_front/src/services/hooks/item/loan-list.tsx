import { ApiEndpoint, type Loan } from "./context";

const API = ApiEndpoint

export const getLoans = async (): Promise <Loan[]> => {
    const response = await fetch(`${API}/loan/list/`, {
        method: 'GET',
        headers: { 'Content-Type': 'application-json' }
    });

    if (!response.ok) {
        throw new Error(`Error ${response.status}: ${response.statusText}`)
    }
    
    return response.json();
}
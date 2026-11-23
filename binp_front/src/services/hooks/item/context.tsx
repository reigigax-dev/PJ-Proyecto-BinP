// Variables
export const ApiEndpoint = "http://127.0.0.1:8000/api/v1/item"

// Funciones
export const formatDate = (value: string) => {
    const date = new Date(value);
    return isNaN(date.getTime()) ? value : date.toLocaleDateString("es-CL");
};


// Esquemas
export interface ItemInterface {
    id: number;
    name: string;
    description: string;
    type: string;
    condition: string; 
    amount: number;
    status: string;
    date_registered: string;
}

export interface ItemPaginated<T> {
    count: number;
    next: string | null;
    previous: string | null;
    results: T[];
}


export interface LoanItemsInterface {
    item_fk: number;
    item_name: string;
    item_amount: number;
    message: string;
    loan_return: string;
}

export interface LoanInterface {
    id: number;
    user_fk: number;
    loan_motive: string;
    borrower_fk: number;
    total_item_amount: number;
    loan_items: LoanItemsInterface[];
    loan_creation: string;
};
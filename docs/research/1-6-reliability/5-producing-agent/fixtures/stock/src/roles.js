const RANK = { worker: 1, shiftLead: 2, storeManager: 3 };

/** A higher role can do everything a lower one can. */
export const hasRole = (person, role) => RANK[person.role] >= RANK[role];

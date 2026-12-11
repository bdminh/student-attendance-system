export interface StatisticByMonth{
    malop?: string;
    maso?: string;
    lastname?: string;
    name?: string;
    date?: string;
    time?: string;
    subject?: string;
    status?: string;
    nhanxet?: string;
}

export interface StatisticByMonthBySubject{
    date?: string;
    time?: string;
    subject?: string;
    slc?: string;
    slv?: string;
}

export interface StatisticByMonthByStudent{
    malop?: string;
    maso?: string;
    lastname?: string;
    name?: string;
    subject?: string;
    slc?: string;
    slv?: string;
}

export interface DSLop {
    malop?: string
}

export interface ListSubject {
    idtimesubject?: number
    name?: string
    time?: string
}
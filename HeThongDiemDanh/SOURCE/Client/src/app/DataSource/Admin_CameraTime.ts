export interface DSGLV {
  idtimework?: number;
  idcamera?: number;
  time?: string;
  date?: string;
  room?: string;
  malop?: string;
  subject?: string;
}

export interface DSLop {
  malop?: string;
}

export interface DSIDCamera {
  idcamera?: string;
}

export interface ListTimeSubject {
  idtimesubject?: number;
  name?: string;
  time?: string;
}

export interface ListSubject {
  idsubject?: number;
  name?: string;
}
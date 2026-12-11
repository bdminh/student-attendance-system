import { Injectable } from '@angular/core';
import { HttpClient, HttpParams, HttpHeaders } from '@angular/common/http';
import { DomSanitizer } from '@angular/platform-browser';

@Injectable({
  providedIn: 'root'
})
export class HSSV_PostAnhService {

  server: string = "http://localhost:5000/api"

  constructor(
    private http: HttpClient,
    private domSanitizer: DomSanitizer
    ) { }

  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GetDanhSachHinhAnh(username){
    const stringparams = 'username=' + username;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    
    return this.http.get<any>(this.server + '/hssv-image', options);
  }

  public DeleteHinhAnh(id){
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      id: id
    }
    return this.http.post<any>(this.server + '/hssv-image-del', params, { headers });
  }

  public PostAnh(formData){
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    return this.http.post<any>(this.server + '/hssv-uploadimages', formData, { headers }); //{ reportProgress: false, observe: 'events'}); 
  }

}

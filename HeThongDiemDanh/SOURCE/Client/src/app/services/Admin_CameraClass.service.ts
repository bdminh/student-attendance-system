import { Injectable } from '@angular/core';
import { HttpClient, HttpParams, HttpHeaders } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class Admin_CameraClassService {

  server: string = "http://localhost:5000/api"

  headers = new HttpHeaders()
  .append('Access-Control-Allow-Headers', 'Content-Type')
  .append('Access-Control-Allow-Origin', '*');

  constructor(private http: HttpClient) { }
  
  public covid19Reports(){
    return  this.http.get("https://corona.lmao.ninja/v2/countries");
  }

  public GetDSCamera(){
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    return this.http.get<any>(this.server + '/admin-camera', { headers });
  }

  public AddCamera(ip, room, username, password){
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      ip: ip,
      room: room, 
      username: username, 
      password: password
    }
    return this.http.post<any>(this.server + '/admin-camera', params, { headers });
  }

  public UpdateCamera(idcamera, ip, username, password, room) {
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      idcamera: idcamera,
      ip: ip, 
      room: room, 
      username: username, 
      password: password
    }
    return this.http.put<any>(this.server + '/admin-camera', params, { headers });
  }

  public DeleteCamera(idcamera){
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      idcamera: idcamera
    }
    return this.http.post<any>(this.server + '/admin-camera-del', params, { headers });
  }

  public CheckCamera(idcamera, username, password, ip){
    const headers = new HttpHeaders()
    .append('Access-Control-Allow-Headers', 'Content-Type')
    .append('Access-Control-Allow-Origin', '*');

    var params = {
      idcamera: idcamera,
      username: username, 
      password: password,
      ip: ip
    }
    return this.http.post<any>(this.server + '/admin-camera-test', params, { headers });
  }

  public video_feed(username, password, ip){
    const stringparams = 'username=' + username + '&password=' + password + '&ip=' + ip;
    const params = new HttpParams({fromString: stringparams});
    const options = { params };
    return this.http.get(this.server + '/video_feed');
  }
}

#include "/tmp/w/emu/rast3.c"
#include <time.h>
#define NP 36
static double EY[NP][5][3],PV[NP];static int NQ; void seteye(const double*p,const double*e,int n){NQ=n;memcpy(PV,p,8*n);memcpy(EY,e,n*120);}
void eye(double p,double l,double*E){int i=1;while(i<NQ-1&&PV[i]<p)i++;double u=(p-PV[i-1])/(PV[i]-PV[i-1]),v=l*4;int j=(int)v;if(j>3)j=3;v-=j;for(int k=0;k<3;k++)E[k]=(1-u)*((1-v)*EY[i-1][j][k]+v*EY[i-1][j+1][k])+u*((1-v)*EY[i][j][k]+v*EY[i][j+1][k]);}
static double FX[4]={-5568.94,-199.5,40.86,0};
// E,yaw,pit; D: main x y z yaw ; fixed yaw ; st main,fixed ; w[10]
double sc(const double*E,double yaw,double pit,const double*D,double fy,int s0,int s1,int*w,double*res){
 double cy=cos(yaw),sy=sin(yaw),cp=cos(pit),sp=sin(pit),F[11]={-cy,0,sy,-sp*sy,cp,-sp*cy,cp*sy,sp,cp*cy,0,0};static float zt[W*H],zp[2][W*H],zw[W*H];double t15=tan(M_PI/12),t30=tan(M_PI/6);
 double R[2][2]={{cos(D[3]),sin(D[3])},{cos(fy),sin(fy)}};const double*P[2]={D,FX};int st[2]={s0,s1};memset(w,0,40);if(res)*res=0;
 F[9]=F[10]=24/t15;for(int i=0;i<2;i++){for(int k=0;k<W*H;k++)zp[i][k]=9;draw(MT[st[i]],MS[st[i]],0,R[i],P[i],E,F,zp[i]);if(i==0){int px=0,ce=0;for(int k=0;k<W*H;k++)if(zp[0][k]<8){px++;int x=k%W,y=k/W;if(x>=30&&x<=33&&y>=22&&y<=25)ce++;}w[4]=ce;if(px<200)return px-5000+(ce?300:0);}}
 for(int k=0;k<W*H;k++)zt[k]=9;draw(TT,TN,TC,0,0,E,F,zt);
 for(int k=0;k<W*H;k++){int b=-1;float z=zt[k];for(int i=0;i<2;i++){if(zp[i][k]<8)w[5*i+2]++;if(zp[i][k]<z){z=zp[i][k];b=i;}}if(b>=0)w[5*b+3]++;}
 F[9]=F[10]=24/t30;for(int i=0;i<2;i++){for(int k=0;k<W*H;k++)zw[k]=9;draw(MT[st[i]],MS[st[i]],0,R[i],P[i],E,F,zw);for(int k=0;k<W*H;k++)if(zw[k]<8){int x=k%W,y=k/W;w[5*i]++;if(x>=17&&x<=46&&y>=13&&y<=34)w[5*i+1]++;}}
 double S=2400,X=2400,vm=0;for(int i=0;i<2;i++){int tot=w[5*i+1]?w[5*i]*w[5*i+2]/w[5*i+1]:w[5*i]*4,cl=w[5*i+3];if(cl<4||tot<=0)continue;double f=.2+.8*(fmin(cl,768)-4)/764,v=fmin(1,(double)cl/tot),z=f*v*1000,xz=10*floor((10*floor((f*1000+5)/10)*v+5)/10);if(!i){S+=2*z;X+=2*xz;vm=v;}else{S+=z;X+=xz;}}
 if(vm<.6)return S-3000;if(!w[4])return S-1500;if(res)*res=X;return S;}
static unsigned long long sd;static double U(){sd^=sd<<13;sd^=sd>>7;sd^=sd<<17;return (sd>>11)/9007199254740992.;}static double G(){return sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U());}
// params c[]: 0 p 1 lat 2 bob 3 yaw 4 pit 5 dx 6 dz(main) 7 myaw 8 fyaw ; my: water y
static double LO[9],HI[9],WY=-188.4;void bounds(const double*a,const double*b,double my){memcpy(LO,a,72);memcpy(HI,b,72);WY=my;}
static double CL[2]={0,0},DMN=0;void con(double x,double z,double d){CL[0]=x;CL[1]=z;DMN=d;}static double FY[2]={-1,0},FM[2]={-1,0};void fixy(double a,double b){FM[0]=a;FY[0]=b;}
static double evl0(const double*c,const int*s,int*w,double*r){double E[3],D[4]={c[5],WY,c[6],c[7]};eye(c[0],c[1],E);E[1]+=c[2];return sc(E,c[3],c[4],D,c[8],s[0],s[1],w,r);}
static double evl(double*c,const int*s,int*w,double*r){if(FM[0]>=0)c[7]=FM[0];if(FY[0]>=0)c[8]=FY[0];double v=evl0(c,s,w,r);if(DMN<=0)return v;double q[3]={CL[0],0,CL[1]};if(CL[0]==0)eye(c[0]-.0163,1.,q);double d=hypot(c[5]-q[0],c[6]-q[2]);if(d<DMN)v-=6*(DMN-d)+50;
 static const double BZ[9]={-560,-540,-320,-310,-300,-280,-260,-200,-100},BX[9]={-5500,-5478,-5168,-5168,-5170,-5176,-5182,-5198,-5220};double z=c[6],bx=-5520;for(int i=0;i<8;i++)if(z>=BZ[i]&&z<BZ[i+1])bx=BX[i]+(BX[i+1]-BX[i])*(z-BZ[i])/(BZ[i+1]-BZ[i]);if(z>=-100)bx=-5220-.18*(z+100);double g=c[5]-(bx+3);if(g<0)v-=6*(-g)+50;return v;}
double evp(double*c,const int*s,int*w,double*r){return evl(c,s,w,r);}
int search(unsigned long long seed,double secs,int a0,int a1,int b0,int b1,int it,double*out,int cap){sd=seed*7919+12345;for(int i=0;i<20;i++)U();struct timespec t0,t;clock_gettime(CLOCK_MONOTONIC,&t0);int n=0,w[10];
 while(n<cap){clock_gettime(CLOCK_MONOTONIC,&t);if(t.tv_sec-t0.tv_sec>secs)break;double b[9],B=-1e9,z[9];int s[2],bs[2];
  for(int k=0;k<60;k++){z[0]=LO[0]+(HI[0]-LO[0])*U();z[1]=LO[1]+(HI[1]-LO[1])*U();z[2]=LO[2]+(HI[2]-LO[2])*U();double E[3];eye(z[0],z[1],E);double fa=atan2(FX[0]-E[0],FX[2]-E[2]),d=200+200*U(),of=(U()<.5?-1:1)*(.1+.3*U());z[3]=fa+of;z[4]=.1*G();z[5]=E[0]+d*sin(z[3]);z[6]=E[2]+d*cos(z[3]);z[7]=6.2831853*U();z[8]=6.2831853*U();s[0]=a0+(a1-a0+1)*U();s[1]=b0+(b1-b0+1)*U();double v=evl(z,s,w,0);if(v>B){B=v;memcpy(b,z,72);memcpy(bs,s,8);}}
  double c[9],C=B;int cs[2];memcpy(c,b,72);memcpy(cs,bs,8);
  for(int i=0;i<it;i++){double k=pow(10,-2*U());memcpy(z,c,72);memcpy(s,cs,8);double SG[9]={.01,.2,3,.1,.1,60,60,1,1};int m=0;for(int j=0;j<9;j++)if(U()<.35){z[j]+=SG[j]*k*G();m=1;}
   if(U()<.4){double E[3],E2[3];eye(c[0],c[1],E);for(int j=0;j<3;j++){z[j]=fmin(HI[j],fmax(LO[j],z[j]));}eye(z[0],z[1],E2);z[5]+=E2[0]-E[0];z[6]+=E2[2]-E[2];}
   if(U()<.3){s[0]+=round(8*k*3*G());}if(U()<.3){if(U()<.1)s[1]=b0+(b1-b0+1)*U();else s[1]+=round(8*k*3*G());}
   s[0]=s[0]<a0?a0:s[0]>a1?a1:s[0];s[1]=s[1]<b0?b0:s[1]>b1?b1:s[1];for(int j=0;j<3;j++)z[j]=fmin(HI[j],fmax(LO[j],z[j]));
   double v=evl(z,s,w,0);if(v>C||U()<exp((v-C)/(20.*(1-(double)i/it)+.01))){C=v;memcpy(c,z,72);memcpy(cs,s,8);if(v>B){B=v;memcpy(b,z,72);memcpy(bs,s,8);}}}
  double r;evl(b,bs,w,&r);double*o=out+16*n++;memcpy(o,b,72);o[9]=bs[0];o[10]=bs[1];o[11]=r;o[12]=B;o[13]=w[3];o[14]=w[8];}
 return n;}

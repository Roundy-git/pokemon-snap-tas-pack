#include <string.h>
#include "mupen64plus-core/src/api/m64p_types.h"
#include "mupen64plus-core/src/api/m64p_plugin.h"
#define X __attribute__((visibility("default")))
static GFX_INFO g;
X m64p_error PluginStartup(m64p_dynlib_handle a,void*b,void(*c)(void*,int,const char*)){return 0;}
X m64p_error PluginShutdown(void){return 0;}
X m64p_error PluginGetVersion(m64p_plugin_type*t,int*v,int*a,const char**n,int*c){if(t)*t=M64PLUGIN_GFX;if(v)*v=0x10000;if(a)*a=0x20200;if(n)*n="nullv";if(c)*c=0;return 0;}
X int InitiateGFX(GFX_INFO i){g=i;return 1;}
X int RomOpen(void){return 1;} X void RomClosed(void){} X void ChangeWindow(void){} X void MoveScreen(int a,int b){} X void ShowCFB(void){} X void UpdateScreen(void){} X void ViStatusChanged(void){} X void ViWidthChanged(void){} X void ProcessDList(void){}
X void ReadScreen2(void*d,int*w,int*h,int f){*w=320;*h=240;} X void SetRenderingCallback(void(*c)(int)){} X void ResizeVideoOutput(int a,int b){} X void FBRead(unsigned a){} X void FBWrite(unsigned a,unsigned s){} X void FBGetFrameBufferInfo(void*p){}
static const unsigned char L[64]={[0 ... 63]=1,[8]=4,[9]=6,[10]=12,[11]=14,[12]=12,[13]=14,[14]=20,[15]=22,[0x24]=2,[0x25]=2};
static unsigned long long buf; static int need;
X void ProcessRDPList(void){unsigned c=*g.DPC_CURRENT_REG&~7u,e=*g.DPC_END_REG&~7u;int xb=*g.DPC_STATUS_REG&1;
 for(;c<e;c+=8){unsigned w=xb?((unsigned*)g.DMEM)[(c&0xfff)>>2]:((unsigned*)g.RDRAM)[(c&0x7fffff)>>2];
  if(need){need--;continue;} int o=(w>>24)&63; need=L[o]-1; if(o==0x29){*g.MI_INTR_REG|=0x20;g.CheckInterrupts();}}
 *g.DPC_START_REG=*g.DPC_CURRENT_REG=*g.DPC_END_REG;}

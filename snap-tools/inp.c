#include <string.h>
#include "mupen64plus-core/src/api/m64p_types.h"
#include "mupen64plus-core/src/api/m64p_plugin.h"
unsigned int g_buttons=0;
#define X __attribute__((visibility("default")))
X m64p_error PluginStartup(m64p_dynlib_handle a,void*b,void(*c)(void*,int,const char*)){return 0;}
X m64p_error PluginShutdown(void){return 0;}
X m64p_error PluginGetVersion(m64p_plugin_type*t,int*v,int*a,const char**n,int*c){if(t)*t=M64PLUGIN_INPUT;if(v)*v=0x10000;if(a)*a=0x20100;if(n)*n="inp";if(c)*c=0;return 0;}
X void ControllerCommand(int c,unsigned char*d){}
X void ReadController(int c,unsigned char*d){}
X void GetKeys(int c,BUTTONS*k){k->Value=c==0?g_buttons:0;}
X void InitiateControllers(CONTROL_INFO i){i.Controls[0].Present=1;i.Controls[0].RawData=0;i.Controls[0].Plugin=1;}
X int RomOpen(void){return 1;}
X void RomClosed(void){}
X void SDL_KeyDown(int a,int b){}
X void SDL_KeyUp(int a,int b){}

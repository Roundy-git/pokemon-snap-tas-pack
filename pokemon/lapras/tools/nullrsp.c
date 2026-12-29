#include "mupen64plus-core/src/api/m64p_types.h"
#include "mupen64plus-core/src/api/m64p_plugin.h"
#define X __attribute__((visibility("default")))
static RSP_INFO r;
X m64p_error PluginStartup(m64p_dynlib_handle a,void*b,void(*c)(void*,int,const char*)){return 0;}
X m64p_error PluginShutdown(void){return 0;}
X m64p_error PluginGetVersion(m64p_plugin_type*t,int*v,int*a,const char**n,int*c){if(t)*t=M64PLUGIN_RSP;if(v)*v=0x10000;if(a)*a=0x20000;if(n)*n="nullrsp";if(c)*c=0;return 0;}
X void InitiateRSP(RSP_INFO i,unsigned*c){r=i;} X void RomClosed(void){}
X unsigned int DoRspCycles(unsigned int n){ unsigned t=((unsigned*)r.DMEM)[0xfc0/4];
 *r.SP_STATUS_REG|=0x203; if(*r.SP_STATUS_REG&0x40)*r.MI_INTR_REG|=1; if(t==1)*r.MI_INTR_REG|=0x20; r.CheckInterrupts(); return n; }

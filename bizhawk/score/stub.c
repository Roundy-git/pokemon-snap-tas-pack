/* parked in the game's own photo-check loop: scores every photo put in the mailbox with the game's code.
   Mailbox and buffers are used uncached (0xA...), because BizHawk scripts write RAM behind the CPU cache. */
typedef unsigned u32;
typedef void* (*F)(void*,void*,void*,int,int,void*);
#define C ((volatile u32*)0xA0500000)
#define G(a) (*(volatile u32*)(a))
#define WAIT ((void(*)(int))0x8000BCA8)
void* stub(void*p){
  static u32 *const buf=(u32*)0x80700000; u32 i,k,n;
  C[0]=0x1234;
  for(;;){
    while(C[1]==C[2]) WAIT(1);
    n=C[1];
    for(i=0;i<n;i++){
      volatile u32*s=(u32*)(0xA0510000+i*0x3A0),*d;
      for(k=0;k<0x3A0/4;k++) buf[k]=s[k];
      ((F)0x800A0EA4)((void*)G(0x803A666C),buf,(void*)G(0x803A6C10),G(0x803A6660),G(0x803A6664),(void*)G(0x803A6C14));
      s=(u32*)0x800BE018; d=(u32*)(0xA0680000+i*0x180);
      for(k=0;k<0x60;k++) d[k]=s[k];
      C[4]=i+1;
    }
    C[2]=n;
  }
}

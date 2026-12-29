typedef unsigned u32; typedef unsigned short u16;
typedef void* (*F)(void*,void*,void*,int,int,void*);
typedef void (*W)(int);
#define C ((volatile u32*)0x80500000)
#define G(a) (*(u32*)(a))
void* stub(void*p){
  C[0]=0x1234;
  for(;;){
    while(C[1]==C[2]) { extern void ohWait(int); ohWait(1);}
    u32 i,n=C[1],k; 
    for(i=0;i<n;i++){
      ((F)0x800A0EA4)((void*)G(0x803A666C),(void*)(0x80510000+i*0x3A0),(void*)G(0x803A6C10),G(0x803A6660),G(0x803A6664),(void*)G(0x803A6C14));
      u32*s=(u32*)0x800BE018,*d=(u32*)(0x80680000+i*0x180);
      for(k=0;k<0x60;k++)d[k]=s[k];
      if(C[3]){ s=(u32*)G(0x803A6C10); d=(u32*)(0x80700000); for(k=0;k<0x27000/4;k++) d[k]=s[k]; }
      C[4]=i+1;
    }
    C[2]=n;
  }
}

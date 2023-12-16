#include<stdio.h>

int main(){
     int num,n1,arr[10],i=0;
     printf("Enter number : ");
     scanf("%d",&num);
     while(num!=0){
          n1 = num/2;
          arr[i] = num%2;
          i=i+1;
          num = n1;
     }
     for (int j = 0; j< i; j++)
     {
          printf("%d",arr[j]);
     }
     
     return 0;
}
#include<iostream>
using namespace std;
int main(){
    int i=2;
    while(i<=20){
        if(i==14){
           continue;
        }
        cout<<" value of i: "<< i <<endl;
        i++;
    }

    return 0;
    

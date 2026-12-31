/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package assignment2_2211635_falikh_q2;

/**
 *
 * @author FALIKH FIKRI
 */
public class Assignment2_2211635_FALIKH_Q2 {
    public static void main(String[] args) {
        int[] number = new int[10];
        Number(number);
        sortedOrder(number);
        display(number);
    }
    public static void Number(int[]number){
        for (int i = 0; i < number.length; i++) {
            int num = (int)(Math.random() * 21);
            
            boolean repeat = false;
            for (int j = 0; j <= i; j++) {
                if (number[j] == num) {
                    repeat = true;
                    break;
                }
            }
            if (repeat) {
                i--;
            }
            else {
                number[i] = num;
            }
        }
    }
    public static void sortedOrder(int[]number){
        for (int i = 0; i < number.length; i++) {
            for (int j = i + 1; j < 10; j++) {
                if (number[i] > number[j]) {
                    int temp = number[i];
                    number[i] = number[j];
                    number[j] = temp;
                }
            }
        }
    }
    
    public static void display(int[]number){
        for( int i=0; i<number.length; i++ ){
            System.out.print(number[i]+" ");
        }
    }   
}



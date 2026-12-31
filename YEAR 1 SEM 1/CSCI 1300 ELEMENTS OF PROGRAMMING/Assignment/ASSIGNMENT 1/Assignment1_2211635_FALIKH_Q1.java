/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package assignment1_2211635_falikh_q1;

/**
 *
 * @author FALIKH FIKRI
 */
public class Assignment1_2211635_FALIKH_Q1 {

    /**
     * @param args the command line arguments
     */
    public static void main(String[] args) {
        // TODO code application logic here
        
        // QUESTION 1 //
        
        int randNum = 50 + (int)(Math.random()*9951);
        int digit, sum = 0;  
        
        System.out.println("The random is " + randNum );
        
        while(randNum > 0){   
            digit = randNum % 10;  
            sum = sum + digit;  
            randNum = randNum / 10;  
        }  
        System.out.println("The sum of the digit is "+sum);    
    }
    
}

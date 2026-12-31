/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package assignment1_2211635_falikh_q2;

import java.util.Scanner;

/**
 *
 * @author FALIKH FIKRI
 */
public class Assignment1_2211635_FALIKH_Q2 {

    /**
     * @param args the command line arguments
     */
    public static void main(String[] args) {
        // TODO code application logic here
        
        // QUESTION 2 //
        
       Scanner input = new Scanner(System.in);
       System.out.println("Type the in number (1-7) and time of interest ");
       int num = input.nextInt();
       double time = input.nextDouble();
       
       if (num > 0 && num < 6){
           if(time >= 7.00 && time <= 19.00)
               System.out.println("Lectures");
           else if (time > 19.00 && time <= 21.30)
               System.out.println("Rest");
           else if (time > 21.30 && time <= 23.30)
               System.out.println("Assignment/ Study");  
           else if (time > 23.30 && time < 24.00 || time <= 5.00)
               System.out.println("Sleep");
           else 
               System.out.println("Invalid");
       }
       else if (num == 6){
           if(time >= 7.00 && time <= 10.00)
               System.out.println("Washing clothes, tidy room"); 
           else if (time > 10.00 && time <= 14.00)
               System.out.println("Outing");
           else if (time > 14.00 && time <= 21.30)
               System.out.println("Rest");
           else if (time > 21.30 && time <= 23.00)
               System.out.println("Assignment/ Study");           
           else if (time > 23.00 && time < 24.00 || time <= 5.00)
               System.out.println("Sleep");
           else 
               System.out.println("Invalid time");
       }
       else if (num == 7){
           if(time >= 7.00 && time <= 10.00)
               System.out.println("Washing clothes, tidy room"); 
           else if (time > 10.00 && time <= 23.00)
               System.out.println("Assignment/ Study/ Rest");
           else 
               System.out.println("Invalid time");
       }   
       else{
           System.out.println("Invalid");
       }
   }
}

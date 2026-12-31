/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package assignment2_2211635_falikh_q1;

/**
 *
 * @author FALIKH FIKRI
 */
public class Assignment2_2211635_FALIKH_Q1 {
    public static void main(String[] args) {
        boolean[] lockers = new boolean[10];
        
        for (int i = 1; i < 10; i++){
            lockers[i]=false;
        }
            
        for (int s = 1; s <= 10; s++) {
            for (int l = s - 1; l < lockers.length; l += s) {
                lockers[l] = !lockers[l];
            }
        }
        for (int i = 0; i < lockers.length; i++) {
            if (lockers[i]) {
                System.out.println("Locker " + (i + 1) + " is open.");
            }
        }
    }
}
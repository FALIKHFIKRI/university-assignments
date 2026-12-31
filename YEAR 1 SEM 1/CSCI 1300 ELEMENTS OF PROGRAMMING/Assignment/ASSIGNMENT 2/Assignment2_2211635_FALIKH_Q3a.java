/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package assignment2_2211635_falikh_q3;
import java.io.File;  // Import the File class
import java.io.FileWriter;   // Import the FileWriter class
import java.io.IOException;  // Import the IOException class to handle errors


/**
 *
 * @author FALIKH FIKRI
 */
public class Assignment2_2211635_FALIKH_Q3a {
    public static void main(String[] args) {
        try {
            File myObj = new File("Scores.txt");
            if (myObj.createNewFile()) {
                System.out.println("File created: " + myObj.getName());
            }else {
                System.out.println("File already exists.");
            }
        } catch (IOException e){
            System.out.println("An error occurred.");
            e.printStackTrace();
        }
        try {
            FileWriter myWriter = new FileWriter("Scores.txt");
            myWriter.write("Johan Adam EOP 90\n" + "Amelia Rizal EOP 85");
            myWriter.close();
            System.out.println("Successfully wrote to the file.");
        }catch (IOException e){
            System.out.println("An error occurred.");
            e.printStackTrace();
        }
    }
}
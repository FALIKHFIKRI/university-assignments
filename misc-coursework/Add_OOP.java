package testproject;

import java.util.Scanner;

 class Addition{
	
	int num1, num2, sum;
	
	public Addition(){}
	
	public Addition(int num1, int num2) {
		this.num1  = num1;
		this.num2 = num2;
	}
	
	public int sum() {
		return num1+num2;
	}
}
 public class AddMain {
	
	public static void main(String[] args) {
		
		System.out.println("Test");
		Scanner obj = new Scanner(System.in);
		
		System.out.println("Enter 2 numbers");
		
		int num1 = obj.nextInt();
		int num2 = obj.nextInt();
		
		Addition obj2 = new Addition(num1, num2);
		
		System.out.println(obj2.sum());
		
	}

}


package section3;

import java.math.BigInteger;
import java.math.BigDecimal;

class Conversion{
	
	Conversion(){}
	
	public void autoboxing() {
	int i =10;
	Integer obj1 = Integer.valueOf(i);
	System.out.println(obj1);
	int j = 20;
	Integer obj2 = j;
	System.out.println(obj2);
	int k = 30;
	Integer obj3 = new Integer(k);
	System.out.println(obj3);
	Integer obj4 = new Integer(25);
	System.out.println(obj4);
	Integer obj5 = new Integer("2002");
	System.out.println(obj5);}
	
	public void autounboxing() {
		Integer obj6 = new Integer(40);
		int l = obj6;
		System.out.println(l);}
		
	public void BigIntBigDec() {
	BigInteger obj7 = new BigInteger("12345678901234567890");
	BigInteger obj9 = new BigInteger("12345678901234567890");
	System.out.println(obj7);
	System.out.println(obj7.add(obj9));
	BigDecimal obj8 = new BigDecimal("1234567890.12345678901234567890");	
	BigDecimal obj10 = new BigDecimal("1234567890.12345678901234567890");	
	System.out.println(obj8);
	System.out.println(obj8.add(obj10));}
	
	public void StringMethods() {
		String str1 = "Hello";
		String str2 = "World";
		System.out.println(str1 + " " + str2);
		System.out.println(str1.concat(str2));
		System.out.println(str1.toUpperCase());
		System.out.println(str1.toLowerCase());
		System.out.println(str1.length());}
	
	public void StringBuilderBuffer() {
		
		StringBuilder sb1 = new StringBuilder("Hello");
		StringBuffer sb2 = new StringBuffer("World");
	}
	}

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

public class ThinkingInObjects {
	
	public static void main(String[] args) {
		
		System.out.println("Test");
		Scanner obj = new Scanner(System.in);
		
		System.out.println("Enter 2 numbers");
		
		int num1 = obj.nextInt();
		int num2 = obj.nextInt();
		
		Addition obj2 = new Addition(num1, num2);
		
		System.out.println(obj2.sum());
		
		
		
		
		
		
		Conversion callingobject = new Conversion();
		callingobject.autoboxing();
		callingobject.autounboxing();
		callingobject.BigIntBigDec();
		callingobject.StringMethods();

	}}

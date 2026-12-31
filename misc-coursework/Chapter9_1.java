package testproject;

import static java.lang.Math.*;

    class Person{
    
    private  String name;
    private  int age;
    private static int numPersons = 0;
    
    public String name1 = "Adam";
    
    public Person() {
        
    }
    
    public Person (String name, int age) {
        this.name = name;
        this.age = age;
        numPersons++;
    }
    
    public String getName() {
        return name;
    }
    
    public int getAge() {
        return age;
    } 
    
    public void setName(String name) {
        this.name = name;
    }
    
    public void setAge(int age) {
        this.age = age;
    }
    
    public static int getNumPersons() {
        return numPersons;
    }
    
    @Override 
    public String toString() {
        return "Name:" + name + ", Age:" + age;
    }
}

public class OOPConcepts {
    
    public static void main(String[] args) {
        
        Person person1 = new Person();
        Person person2 = new Person("John",25);
        Person person3 = new Person("Maryam",19);
        System.out.println(person2.getName());
        System.out.println(person2.name1);
        //System.out.println(person2.getNumPersons());
        System.out.println(Person.getNumPersons());
        System.out.println(person2.toString());
        System.out.println(random());
        
        Person[] persons = {person1,person2,person3};
        for (int i =0; i < persons.length; i++ )
        {
            System.out.println(persons[i].toString());
        }
        
        modifyPerson(person2,"Khadija",21);
        System.out.println(person2.toString());
        
    }
    
    public static void modifyPerson(Person person,
            String name, int age) {
        person.setName(name);
        person.setAge(age);
    }

}

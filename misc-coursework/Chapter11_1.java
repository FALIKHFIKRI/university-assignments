package testproject;
import java.util.ArrayList;


class Animal{
  
  protected String name;
  
  public Animal() {}
  
  public Animal (String name) {
    this.name = name;
  }
  
  public void eat() {
    System.out.println(name + "is eating.");
  }
}

class Dog extends Animal {
  
  public Dog() {}
  
  public Dog(String name) {
  
    super(name);
    this.name = name;
    
}
@Override
  public void eat() {
    System.out.println(name + "is eating dog food");
  }

public void bark() {
  System.out.println(name + "is barking.");
}}

class Cat extends Animal{
  
  public Cat() {}
  
  public Cat(String name) {
    this.name = name;
  }
  @Override
  public void eat() {
    System.out.println(name + "is eating cat food");
  }
  public void meow() {
    System.out.println(name + "is meowing");
  }
}


 



public class Chapter11_1 {

  public static void main(String[] args) {
  
    Animal animal = new Animal("Generic Animal");
    Dog dog = new Dog("Tiger");
    Cat cat = new Cat("Fox");
    Cat cat1 = new Cat("Bou");
    
    animal.eat();
    dog.eat();
    cat.eat();
    cat1.eat();
    
Animal[] animals = {new Animal("Animal1"),
          new Dog("Dog1"),
          new Cat("Cat1")};

for (int i=0; i<animals.length; i++) {
  animals[i].eat();}
  
  Animal animal2 = new Dog("Rex");
  if (animal2 instanceof Dog) {
    Dog dog2 = (Dog) animal2;
    dog2.bark();
  }
  
  Animal animal3 = new Animal("Bob");
  Animal animal4 = new Animal("Bob");
  
  System.out.println(animal3.equals(animal4));
  System.out.println(animal3.equals(animal2));
  System.out.println(animal3.equals(animal3));
  
  //Array List
  
  ArrayList<String> list = new ArrayList<>();
  
  list.add("A");
  list.add("B");
  list.add("C");
  
  System.out.println(list);
  
  list.remove("B");
  
  System.out.println(list);
  
  System.out.println("The index of C is" +
            list.indexOf("C"));
  list.add("C");
  
  System.out.println(list);

  System.out.println("The index of C is" +
      list.indexOf("C"));
  
  list.add(1,"Hello");

  System.out.println(list);

  list.remove(1);
  
  System.out.println(list);

  list.add("C");
  list.add(2,"Test");
  System.out.println(list);
  
  list.remove("C");
  System.out.println(list);


  
  

}

  }



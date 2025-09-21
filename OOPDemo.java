// Parent class
class Animal {
    String name;

    Animal(String name) {
        this.name = name;
    }

    void speak() {
        System.out.println(name + " makes a sound.");
    }
}

// Child class inheriting from Animal
class Dog extends Animal {
    Dog(String name) {
        super(name);
    }

    // Method overriding
    @Override
    void speak() {
        System.out.println(name + " barks.");
    }
}

public class OOPDemo {
    public static void main(String[] args) {
        Animal animal = new Animal("Generic Animal");
        Dog dog = new Dog("Rex");

        animal.speak(); // Output: Generic Animal makes a sound.
        dog.speak();    // Output: Rex barks.
    }
}


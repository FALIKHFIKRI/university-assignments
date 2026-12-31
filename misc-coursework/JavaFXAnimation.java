package com.example.javafxproject;

import javafx.animation.*;
import javafx.application.Application;
import javafx.event.ActionEvent;
import javafx.event.EventHandler;
import javafx.scene.Scene;
import javafx.scene.control.Button;
import javafx.scene.input.KeyEvent;
import javafx.scene.input.MouseEvent;
import javafx.scene.layout.StackPane;
import javafx.scene.paint.Color;
import javafx.scene.shape.Circle;
import javafx.stage.Stage;
import javafx.util.Duration;

public class JavaFXAnimation extends Application {

    public static void main(String[] args) {
        launch(args);
    }

    @Override
    public void start(Stage primaryStage) {
        // Create a circle
        Circle circle = new Circle(50, Color.BLUE);

        // Create a fade transition
        FadeTransition fadeTransition = new FadeTransition(Duration.seconds(1), circle);
        fadeTransition.setFromValue(1.0);
        fadeTransition.setToValue(0.1);
        fadeTransition.setCycleCount(Animation.INDEFINITE);
        fadeTransition.setAutoReverse(true);

        // Create a button
        Button button = new Button("Start Animation");

        // Event handling using lambda expression
        button.setOnAction(event -> {
            if (fadeTransition.getStatus() == Animation.Status.RUNNING) {
                fadeTransition.stop();
                button.setText("Start Animation");
            } else {
                fadeTransition.play();
                button.setText("Stop Animation");
            }
        });

        // Set up event handlers using inner classes
        EventHandler<MouseEvent> circleMouseEventHandler = new CircleMouseEventHandler();
        circle.setOnMouseClicked(circleMouseEventHandler);

        EventHandler<KeyEvent> buttonKeyEventHandler = new ButtonKeyEventHandler();
        button.setOnKeyPressed(buttonKeyEventHandler);

        // Set up event handlers using anonymous inner classes
        circle.setOnMouseEntered(new EventHandler<MouseEvent>() {
            @Override
            public void handle(MouseEvent event) {
                circle.setFill(Color.RED);
            }
        });

        button.setOnKeyReleased(new EventHandler<KeyEvent>() {
            @Override
            public void handle(KeyEvent event) {
                if (event.getCode().toString().equals("SPACE")) {
                    fadeTransition.stop();
                    button.setText("Start Animation");
                }
            }
        });

        // Create a stack pane and add the circle and button
        StackPane root = new StackPane();
        root.getChildren().addAll(circle, button);

        // Set up the scene and show the stage
        Scene scene = new Scene(root, 300, 300);
        primaryStage.setScene(scene);
        primaryStage.setTitle("Event Driven Demo");
        primaryStage.show();
    }

    // Handler class using inner class
    private class CircleMouseEventHandler implements EventHandler<MouseEvent> {
        @Override
        public void handle(MouseEvent event) {
            if (event.getEventType() == MouseEvent.MOUSE_CLICKED) {
                System.out.println("Circle clicked");
            }
        }
    }

    // Handler class using inner class
    private class ButtonKeyEventHandler implements EventHandler<KeyEvent> {
        @Override
        public void handle(KeyEvent event) {
            if (event.getCode().toString().equals("ENTER")) {
                System.out.println("Button entered");
            }
        }
    }
}

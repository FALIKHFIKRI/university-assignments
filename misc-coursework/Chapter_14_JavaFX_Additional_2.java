package com.example.javafxproject;


import javafx.application.Application;
import javafx.scene.Scene;
import javafx.scene.image.Image;
import javafx.scene.image.ImageView;
import javafx.scene.layout.*;
import javafx.scene.paint.Color;
import javafx.scene.shape.*;
import javafx.scene.text.Font;
import javafx.scene.text.Text;
import javafx.stage.Stage;

public class JavaFXDemo extends Application {

    @Override
    public void start(Stage primaryStage) {
        // Create a StackPane
        StackPane stackPane = new StackPane();

        // Create an Image and ImageView
        String imagePath ="C:/Users/YOURUSERNAME/Desktop/image.jpg"; // Replace YOURUSERNAME by the username of your windows

        //String imagePath = "/Users/YOURUSERNAME/Desktop/image.jpg"; (For MAC users comment the above line and use this and replace YOURUSERNAME by the username of your MAC)

        Image image = new Image("file:" + imagePath);
        ImageView imageView = new ImageView(image);
        stackPane.getChildren().add(imageView);

        // Create a FlowPane
        FlowPane flowPane = new FlowPane();
        flowPane.setPrefWidth(400);
        flowPane.setHgap(10);
        flowPane.setVgap(10);
        flowPane.setStyle("-fx-background-color: #f0f0f0");

        // Create a Text node
        Text text = new Text("Hello, Graduate Class!");
        text.setFont(Font.font("Arial", 20));
        flowPane.getChildren().add(text);

        // Create shapes using Line, Circle, Rectangle, Ellipse, Arc, Polygon, and Polyline classes
        Line line = new Line(0, 0, 200, 200);
        Circle circle = new Circle(100);
        Rectangle rectangle = new Rectangle(100, 100);
        Ellipse ellipse = new Ellipse(100, 50);
        Arc arc = new Arc(100, 100, 50, 50, 0, 180);
        Polygon polygon = new Polygon(50, 0, 0, 100, 100, 100);
        Polyline polyline = new Polyline(0, 0, 100, 100, 200, 0);

        flowPane.getChildren().addAll(line, circle, rectangle, ellipse, arc, polygon, polyline);

        // Create a GridPane
        GridPane gridPane = new GridPane();
        gridPane.setHgap(10);
        gridPane.setVgap(10);
        gridPane.setStyle("-fx-background-color: #f0f0f0");

        // Create a Text node for each cell in the grid
        for (int row = 0; row < 3; row++) {
            for (int col = 0; col < 3; col++) {
                Text cellText = new Text("Cell " + (row + 1) + "-" + (col + 1));
                cellText.setFont(Font.font("Arial", 16));
                gridPane.add(cellText, col, row);
            }
        }

        // Create a BorderPane
        BorderPane borderPane = new BorderPane();
        borderPane.setTop(flowPane);
        borderPane.setCenter(gridPane);

        // Create an HBox
        HBox hBox = new HBox();
        hBox.setSpacing(10);
        hBox.setStyle("-fx-background-color: #f0f0f0");

        // Create rectangles with different colors in the HBox
        Rectangle redRectangle = new Rectangle(50, 50, Color.RED);
        Rectangle greenRectangle = new Rectangle(50, 50, Color.GREEN);
        Rectangle blueRectangle = new Rectangle(50, 50, Color.BLUE);

        hBox.getChildren().addAll(redRectangle, greenRectangle, blueRectangle);
        borderPane.setBottom(hBox);

        // Create a VBox
        VBox vBox = new VBox();
        vBox.setSpacing(10);
        vBox.setStyle("-fx-background-color: #f0f0f0");

        // Create text nodes with different fonts in the VBox
        Text text1 = new Text("Text 1");
        text1.setFont(Font.font("Arial", 14));
        Text text2 = new Text("Text 2");
        text2.setFont(Font.font("Verdana", 16));
        Text text3 = new Text("Text 3");
        text3.setFont(Font.font("Courier", 18));

        vBox.getChildren().addAll(text1, text2, text3);
        borderPane.setLeft(vBox);

        // Set the BorderPane as the root of the scene
        stackPane.getChildren().add(borderPane);
        Scene scene = new Scene(stackPane, 800, 600);

        // Set the scene on the primary stage
        primaryStage.setScene(scene);

        // Set the stage title
        primaryStage.setTitle("JavaFX Demo");

        // Show the stage
        primaryStage.show();
    }

    public static void main(String[] args) {
        launch(args);
    }
}

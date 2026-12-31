package assignment;

// MUHAMMAD FALIKH FIKRI BIN MOHD FAUZI 2211635

import javafx.application.Application;
import javafx.geometry.Pos;
import javafx.scene.Scene;
import javafx.scene.control.*;
import javafx.scene.layout.*;
import javafx.scene.paint.Color;
import javafx.scene.shape.Circle;
import javafx.scene.shape.Line;
import javafx.scene.text.Font;
import javafx.scene.text.FontWeight;
import javafx.scene.text.Text;
import javafx.stage.Stage;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

import javafx.embed.swing.SwingFXUtils;
import javafx.scene.SnapshotParameters;
import javafx.stage.FileChooser;
import javax.imageio.ImageIO;


public class assignmentshapes extends Application {

    private static final int WINDOW_WIDTH = 800;
    private static final int WINDOW_HEIGHT = 600;

    private Random random = new Random();
    private List<Circle> circles = new ArrayList<>();
    private List<Text> labels = new ArrayList<>();
    private Line distanceLine = new Line();
    private CheckBox showLabelsCheckbox;
    private Stage primaryStage;
    private Circle selectedCircle1;
    private Circle selectedCircle2;
    private Text distanceLabel;
    private Font[] fonts = {
            Font.font("Arial", FontWeight.BOLD, 12),
            Font.font("Verdana", FontWeight.BOLD, 12),
            Font.font("Courier New", FontWeight.BOLD, 12),
            Font.font("Tahoma", FontWeight.BOLD, 12)
    };

    public static void main(String[] args) {
        launch(args);
    }

    @Override
    public void start(Stage primaryStage) {
        this.primaryStage = primaryStage;
        primaryStage.setTitle("Assignment Shapes");

        // Users can specify the number of shape they want to generate
        Label numberLabel = new Label("Number of Shapes:");
        TextField numberTextField = new TextField();
        numberTextField.setPrefWidth(50);
        Button generateButton = new Button("Generate");
        generateButton.setOnAction(event -> generateShapes(Integer.parseInt(numberTextField.getText())));

        // Uers can enter a maximum limit for the size of the generated shapes
        Label maxSizeLabel = new Label("Max Size:");
        TextField maxSizeTextField = new TextField();
        maxSizeTextField.setPrefWidth(50);
        Button applySizeButton = new Button("Apply");
        applySizeButton.setOnAction(event -> applyMaxSize(Integer.parseInt(maxSizeTextField.getText())));


        // Show labels checkbox
        showLabelsCheckbox = new CheckBox("Show Labels");
        showLabelsCheckbox.setOnAction(event -> toggleLabels());

        HBox controlsBox = new HBox(10, numberLabel, numberTextField, generateButton,
                maxSizeLabel, maxSizeTextField, applySizeButton, showLabelsCheckbox);
        controlsBox.setAlignment(Pos.CENTER);
        controlsBox.setPrefHeight(50);

        Pane shapesPane = new Pane();
        shapesPane.setPrefSize(WINDOW_WIDTH, WINDOW_HEIGHT - controlsBox.getPrefHeight());

        Button exportButton = new Button("Export");
        exportButton.setOnAction(event -> exportImage(shapesPane));
        controlsBox.getChildren().add(exportButton);

        VBox root = new VBox(controlsBox, shapesPane);
        VBox.setVgrow(shapesPane, Priority.ALWAYS);

        Scene scene = new Scene(root, WINDOW_WIDTH, WINDOW_HEIGHT);
        primaryStage.setScene(scene);
        primaryStage.show();
    }

    // Generate multiple shapes with random sizes and positions on the screen
    private void generateShapes(int number) {
        Pane shapesPane = (Pane) ((VBox) primaryStage.getScene().getRoot()).getChildren().get(1);
        clearShapes();

        for (int i = 0; i < number; i++) {
            double x = random.nextDouble() * (WINDOW_WIDTH - 50);
            double y = random.nextDouble() * (WINDOW_HEIGHT - 100) + 50;
            double radius = random.nextDouble() * 50 + 10;

            Circle circle = new Circle(x, y, radius, generateRandomColor());
            circle.setStroke(Color.BLACK);
            circles.add(circle);
            attachShapeClickHandler(circle);
            shapesPane.getChildren().add(circle);

            // Randomly change the fonts, colors, and sizes of the text displayed on each shape
            Text text = new Text("Circle " + (i + 1));
            text.setFont(fonts[random.nextInt(fonts.length)]);
            text.setFill(generateRandomColor());

            // Adjust text position inside the shape
            double textX = x - text.getBoundsInLocal().getWidth() / 2;
            double textY = y + text.getBoundsInLocal().getHeight() / 4;
            text.setX(textX);
            text.setY(textY);

            labels.add(text);
            shapesPane.getChildren().add(text);


            Text sizeLabel = new Text(String.format("%.1f", radius));
            sizeLabel.setFont(Font.font("Arial", FontWeight.BOLD, 12));
            sizeLabel.setFill(Color.BLACK);
            sizeLabel.setX(x - sizeLabel.getBoundsInLocal().getWidth() / 2);
            sizeLabel.setY(y + radius + 15);

            labels.add(sizeLabel);
            shapesPane.getChildren().add(sizeLabel);
        }

        generateDistanceLine();
    }

    private void clearShapes() {
        Pane shapesPane = (Pane) ((VBox) primaryStage.getScene().getRoot()).getChildren().get(1);
        shapesPane.getChildren().removeAll(circles);
        shapesPane.getChildren().removeAll(labels);
        shapesPane.getChildren().remove(distanceLine);
        shapesPane.getChildren().remove(distanceLabel);
        circles.clear();
        labels.clear();
        selectedCircle1 = null;
        selectedCircle2 = null;
    }

    private void generateDistanceLine() {
        Pane shapesPane = (Pane) ((VBox) primaryStage.getScene().getRoot()).getChildren().get(1);
        shapesPane.getChildren().remove(distanceLine);

        if (selectedCircle1 != null && selectedCircle2 != null) {
            distanceLine.setStartX(selectedCircle1.getCenterX());
            distanceLine.setStartY(selectedCircle1.getCenterY());
            distanceLine.setEndX(selectedCircle2.getCenterX());
            distanceLine.setEndY(selectedCircle2.getCenterY());

            double distance = calculateDistance(selectedCircle1.getCenterX(), selectedCircle1.getCenterY(),
                    selectedCircle2.getCenterX(), selectedCircle2.getCenterY());
            double labelX = (selectedCircle1.getCenterX() + selectedCircle2.getCenterX()) / 2;
            double labelY = (selectedCircle1.getCenterY() + selectedCircle2.getCenterY()) / 2;

            distanceLabel = new Text(String.format("%.1f", distance));
            distanceLabel.setFont(Font.font("Arial", FontWeight.BOLD, 16));
            distanceLabel.setFill(Color.RED);
            distanceLabel.setX(labelX);
            distanceLabel.setY(labelY);

            shapesPane.getChildren().addAll(distanceLine, distanceLabel);
        }
    }

    private void applyMaxSize(int maxSize) {
        for (Circle circle : circles) {
            double newRadius = random.nextDouble() * maxSize + 10;
            circle.setRadius(newRadius);

            if (showLabelsCheckbox.isSelected()) {
                int index = circles.indexOf(circle);
                Text sizeLabel = labels.get(index * 2 + 1);
                sizeLabel.setText(String.format("%.1f", newRadius));
            }
        }
    }

    private void toggleLabels() {
        Pane shapesPane = (Pane) ((VBox) primaryStage.getScene().getRoot()).getChildren().get(1);
        if (showLabelsCheckbox.isSelected()) {
            for (int i = 0; i < circles.size(); i++) {
                shapesPane.getChildren().addAll(labels.get(i * 2), labels.get(i * 2 + 1));
            }
        } else {
            shapesPane.getChildren().removeAll(labels);
        }
    }

    private void attachShapeClickHandler(Circle circle) {
        circle.setOnMouseClicked(event -> handleShapeClick(circle));
    }

    private void handleShapeClick(Circle circle) {
        if (selectedCircle1 == null) {
            selectedCircle1 = circle;
            return;
        }

        if (selectedCircle2 == null && !circle.equals(selectedCircle1)) {
            selectedCircle2 = circle;
            generateDistanceLine();
        }
    }

    private Color generateRandomColor() {
        double r = random.nextDouble();
        double g = random.nextDouble();
        double b = random.nextDouble();
        return new Color(r, g, b, 1.0);
    }

    private double calculateDistance(double x1, double y1, double x2, double y2) {
        return Math.sqrt(Math.pow(x2 - x1, 2) + Math.pow(y2 - y1, 2));
    }
    private void exportImage(Pane shapesPane) {
        FileChooser fileChooser = new FileChooser();

        // Set extension filters for supported image formats
        FileChooser.ExtensionFilter pngFilter = new FileChooser.ExtensionFilter("PNG Files", "*.png");
        FileChooser.ExtensionFilter jpgFilter = new FileChooser.ExtensionFilter("JPEG Files", "*.jpg", "*.jpeg");
        fileChooser.getExtensionFilters().addAll(pngFilter, jpgFilter);

        // Show save dialog
        File file = fileChooser.showSaveDialog(primaryStage);
        if (file != null) {
            try {
                // Create a snapshot of the shapes pane
                SnapshotParameters parameters = new SnapshotParameters();
                parameters.setFill(Color.TRANSPARENT);
                javafx.scene.image.WritableImage image = shapesPane.snapshot(parameters, null);

                // Determine the file format based on the chosen extension filter
                String extension = fileChooser.getSelectedExtensionFilter().getExtensions().get(0);
                String formatName = extension.substring(2).toUpperCase(); // Remove leading "*."

                // Save the snapshot image to the chosen file
                ImageIO.write(SwingFXUtils.fromFXImage(image, null), formatName, file);
            } catch (Exception e) {
                e.printStackTrace();
                // Handle any exceptions that occur during the image export process
            }
        }
    }
}

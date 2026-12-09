# AI-assisted: written with the help of an AI assistant (Claude). See CONTRIBUTIONS.md.
#
# Trains the object classifier with transfer learning (MobileNetV2).
#
# Run split_dataset.py first, then from the project folder:
#     python ml/train_model.py
#
# Result:
#     ml/model/model.keras          the trained model (not on GitHub, too big)
#     ml/model/class_names.json     the labels, in the order of the model output
#     ml/results/history.csv        loss and accuracy after every epoch
#
# Model input:  one RGB picture of ANY size, pixel values 0 to 255.
#               Resizing to 224 x 224 and MobileNetV2 scaling are inside the
#               model, so prediction code does not need to do them.
# Model output: 10 numbers (softmax), one per class, they add up to 1.
#
# Transfer learning idea from the TensorFlow tutorial:
# https://www.tensorflow.org/tutorials/images/transfer_learning

import json
import os

import tensorflow as tf

ML_FOLDER = os.path.dirname(os.path.abspath(__file__))
SPLIT_FOLDER = os.path.join(ML_FOLDER, "data", "split")
MODEL_FOLDER = os.path.join(ML_FOLDER, "model")
RESULTS_FOLDER = os.path.join(ML_FOLDER, "results")

IMAGE_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 15          # training stops earlier if validation loss stops improving
LEARNING_RATE = 0.001
SEED = 51


def load_part(part, shuffle):
    """Load one part of the split ("train", "val" or "test") as batches."""
    return tf.keras.utils.image_dataset_from_directory(
        os.path.join(SPLIT_FOLDER, part),
        image_size=(IMAGE_SIZE, IMAGE_SIZE),
        batch_size=BATCH_SIZE,
        label_mode="int",
        shuffle=shuffle,
        seed=SEED,
    )


def build_model(number_of_classes):
    # MobileNetV2 trained on ImageNet, without its last layer.
    # We freeze it and only train our new last layer.
    base = tf.keras.applications.MobileNetV2(
        input_shape=(IMAGE_SIZE, IMAGE_SIZE, 3),
        include_top=False,
        weights="imagenet",
        pooling="avg",
    )
    base.trainable = False

    inputs = tf.keras.Input(shape=(None, None, 3))
    x = tf.keras.layers.Resizing(IMAGE_SIZE, IMAGE_SIZE)(inputs)

    # Small random changes, only active during training.
    x = tf.keras.layers.RandomFlip("horizontal")(x)
    x = tf.keras.layers.RandomRotation(0.1)(x)
    x = tf.keras.layers.RandomZoom(0.1)(x)

    # MobileNetV2 expects pixels from -1 to 1, not 0 to 255.
    x = tf.keras.layers.Rescaling(1 / 127.5, offset=-1)(x)

    x = base(x, training=False)
    x = tf.keras.layers.Dropout(0.2)(x)
    outputs = tf.keras.layers.Dense(number_of_classes, activation="softmax")(x)

    return tf.keras.Model(inputs, outputs)


def main():
    train_data = load_part("train", shuffle=True)
    val_data = load_part("val", shuffle=False)

    class_names = train_data.class_names
    if val_data.class_names != class_names:
        raise ValueError("train and val have different class folders")
    print("Classes:", class_names)

    model = build_model(len(class_names))
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=LEARNING_RATE),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )
    model.summary()

    os.makedirs(MODEL_FOLDER, exist_ok=True)
    os.makedirs(RESULTS_FOLDER, exist_ok=True)

    callbacks = [
        # Stop when validation loss has not improved for 3 epochs,
        # and keep the weights of the best epoch.
        tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=3,
                                         restore_best_weights=True),
        tf.keras.callbacks.CSVLogger(os.path.join(RESULTS_FOLDER, "history.csv")),
    ]

    model.fit(train_data, validation_data=val_data, epochs=EPOCHS,
              callbacks=callbacks)

    loss, accuracy = model.evaluate(val_data)
    print("Validation accuracy:", round(accuracy, 3))

    model.save(os.path.join(MODEL_FOLDER, "model.keras"))

    # Folder names use "_" (mobile_phone). The phrase module uses spaces.
    labels = []
    for name in class_names:
        labels.append(name.replace("_", " "))
    with open(os.path.join(MODEL_FOLDER, "class_names.json"), "w",
              encoding="utf-8") as f:
        json.dump(labels, f, indent=2)

    print("Saved model and class names to", MODEL_FOLDER)


if __name__ == "__main__":
    main()

# Custom L1 Distance layer module
# This is needed to load the custom model

# Import dependencies
import tensorflow as tf
from tensorflow import keras
from keras.layers import Layer

# Custom L1 Distance Layer from Jupyter # Siamese L1 Distance Class
class L1Dist(Layer):
    
    # Init Method - Inheritance
    def __init__(self, **kwargs):
        super().__init__()
        
    # Similarity Calculation
    def call(self, input_embedding, validation_embedding):
        return tf.math.abs(input_embedding - validation_embedding)
    print(1)
# Siamese-FaceID
A facial recognition application built using a Siamese Neural Network architecture. This app allows users to compare facial images and determine whether they belong to the same person. Ideal for authentication systems, access control, and identity verification use cases.

# 🔍 Features

Face verification using deep learning (Siamese Network)

Real-time or static image comparison

Easy-to-use interface (CLI/Web/GUI - specify your interface)

Supports image preprocessing and face alignment

Extendable for multi-user verification

# 🧠 How It Works

A Siamese Neural Network learns to encode faces into a vector space. During comparison:

Each image is passed through a shared CNN to generate embeddings.

The Euclidean distance between embeddings is calculated.

If the distance is below a threshold, the faces are considered a match.

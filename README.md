# KLH Lost and Found Platform

This project is a Lost and Found platform specifically designed for KLH students. It allows users to post, view, and claim lost items, facilitating the recovery of lost belongings within the KLH community.

## Features

- **User Authentication**: Users can log in using their @klh.edu.in email addresses through Google Authentication.
- **Post Lost Items**: Users can create posts for lost items, including descriptions and images.
- **View Items**: Users can browse through a list of lost items and view details of each item.
- **Claim Items**: Users can claim items that they believe belong to them.

## Setup Instructions

1. **Clone the Repository**:
   ```bash
   git clone <repository-url>
   cd klh-lost-and-found
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install Requirements**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set Up Environment Variables**:
   Copy the `.env.example` to `.env` and fill in the required variables.

5. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

6. **Run the Development Server**:
   ```bash
   python manage.py runserver
   ```

## Docker Setup

To run the application using Docker, follow these steps:

1. **Build the Docker Image**:
   ```bash
   docker-compose build
   ```

2. **Run the Application**:
   ```bash
   docker-compose up
   ```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or features you would like to add.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
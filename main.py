<!DOCTYPE html>
<html>
<head>
  <title>My Portfolio</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">

  <!-- Bootstrap CDN -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>

<body>

<!-- Navbar -->
<nav class="navbar navbar-expand-lg navbar-dark bg-dark">
  <div class="container">
    <a class="navbar-brand" href="#">My Portfolio</a>

    <button class="navbar-toggler" data-bs-toggle="collapse" data-bs-target="#navMenu">
      <span class="navbar-toggler-icon"></span>
    </button>

    <div class="collapse navbar-collapse" id="navMenu">
      <ul class="navbar-nav ms-auto">
        <li class="nav-item"><a class="nav-link" href="#home">Home</a></li>
        <li class="nav-item"><a class="nav-link" href="#about">About</a></li>
        <li class="nav-item"><a class="nav-link" href="#skills">Skills</a></li>
        <li class="nav-item"><a class="nav-link" href="#contact">Contact</a></li>
      </ul>
    </div>
  </div>
</nav>

<!-- Home Section -->
<section id="home" class="bg-primary text-white text-center p-5">
  <h1>Hello, I'm Developer 👩‍💻</h1>
  <p>I build simple and creative websites</p>
</section>

<!-- About Section -->
<section id="about" class="container my-5">
  <h2 class="text-center">About Me</h2>
  <p class="text-center">
    I am a beginner web developer learning HTML, CSS, Bootstrap and Python.
    I love building websites and learning new technologies.
  </p>
</section>

<!-- Skills Section -->
<section id="skills" class="bg-light p-5">
  <div class="container">
    <h2 class="text-center mb-4">My Skills</h2>

    <div class="row text-center">

      <div class="col-md-4">
        <div class="card p-3 shadow">
          <h4>HTML</h4>
          <p>Structure of web pages</p>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card p-3 shadow">
          <h4>CSS & Bootstrap</h4>
          <p>Design and styling websites</p>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card p-3 shadow">
          <h4>Python</h4>
          <p>Backend programming language</p>
        </div>
      </div>

    </div>
  </div>
</section>

<!-- Contact Section -->
<section id="contact" class="container my-5">
  <h2 class="text-center">Contact Me</h2>

  <form class="w-50 mx-auto">
    <input type="text" class="form-control my-2" placeholder="Your Name">
    <input type="email" class="form-control my-2" placeholder="Your Email">
    <textarea class="form-control my-2" placeholder="Message"></textarea>
    <button class="btn btn-primary w-100">Send</button>
  </form>
</section>

<!-- Footer -->
<footer class="bg-dark text-white text-center p-3">
  © 2026 My Portfolio | All Rights Reserved
</footer>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>

</body>
</html>
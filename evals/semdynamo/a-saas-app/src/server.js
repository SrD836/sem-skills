const express = require('express');
const { listForms, createForm } = require('./forms');
const app = express();
app.use(express.json());
app.get('/forms', (req, res) => res.json(listForms()));
app.post('/forms', (req, res) => res.status(201).json(createForm(req.body)));
app.listen(3000);

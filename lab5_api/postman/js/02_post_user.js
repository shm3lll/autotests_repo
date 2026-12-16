const sent = JSON.parse(pm.request.body.raw);
const created = pm.response.json();

pm.test("Статус-код 201 Created", function () {
    pm.response.to.have.status(201);
});

pm.test("Content-Type содержит application/json", function () {
    pm.expect(pm.response.headers.get("Content-Type")).to.include("application/json");
});

pm.test("В ответе есть присвоенный id (число)", function () {
    pm.expect(created).to.have.property("id");
    pm.expect(created.id).to.be.a("number");
});

pm.test("Поля созданного пользователя совпадают с отправленными", function () {
    pm.expect(created.name).to.eql(sent.name);
    pm.expect(created.username).to.eql(sent.username);
    pm.expect(created.email).to.eql(sent.email);
});

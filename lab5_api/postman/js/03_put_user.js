const sent = JSON.parse(pm.request.body.raw);
const updated = pm.response.json();

pm.test("Статус-код 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Структура JSON: есть поля id, name, username, email", function () {
    ["id", "name", "username", "email"].forEach(function (field) {
        pm.expect(updated).to.have.property(field);
    });
});

pm.test("id остался прежним (1)", function () {
    pm.expect(updated.id).to.eql(1);
});

pm.test("Поля обновлены в соответствии с запросом", function () {
    pm.expect(updated.name).to.eql(sent.name);
    pm.expect(updated.email).to.eql(sent.email);
});

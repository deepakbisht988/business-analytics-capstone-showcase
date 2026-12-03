# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Regions(models.Model):
    region_id = models.AutoField(primary_key=True)
    region_name = models.CharField(unique=True, max_length=50)
    state = models.CharField(max_length=100)
    zone = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'regions'


class Customers(models.Model):
    customer_id = models.AutoField(primary_key=True)
    customer_name = models.CharField(max_length=150)
    gender = models.CharField(max_length=20, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    region = models.ForeignKey(Regions, models.DO_NOTHING)
    registration_date = models.DateField()
    customer_segment = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'customers'


class Products(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    subcategory = models.CharField(max_length=100, blank=True, null=True)
    supplier = models.CharField(max_length=100, blank=True, null=True)
    unit_cost = models.DecimalField(max_digits=12, decimal_places=2)
    selling_price = models.DecimalField(max_digits=12, decimal_places=2)
    stock_quantity = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'products'


class Employees(models.Model):
    employee_id = models.AutoField(primary_key=True)
    employee_name = models.CharField(max_length=150)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100, blank=True, null=True)
    region = models.ForeignKey(Regions, models.DO_NOTHING)
    joining_date = models.DateField()
    salary = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'employees'


class Orders(models.Model):
    order_id = models.AutoField(primary_key=True)
    customer = models.ForeignKey(Customers, models.DO_NOTHING)
    employee = models.ForeignKey(Employees, models.DO_NOTHING)
    order_date = models.DateField()
    region = models.ForeignKey(Regions, models.DO_NOTHING)
    order_status = models.CharField(max_length=30)
    shipping_date = models.DateField(blank=True, null=True)
    delivery_date = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'orders'


class OrderItems(models.Model):
    order_item_id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Orders, models.DO_NOTHING)
    product = models.ForeignKey(Products, models.DO_NOTHING)
    quantity = models.IntegerField()
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)
    discount_percent = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'order_items'


class Payments(models.Model):
    payment_id = models.AutoField(primary_key=True)
    order = models.OneToOneField(Orders, models.DO_NOTHING)
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=50)
    payment_status = models.CharField(max_length=30)
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'payments'

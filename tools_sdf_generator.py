def generate_model_sdf(directory, object_name, center_of_mass, inertia_tensor, mass, model_stl_path, scale_factor):

    # http://sdformat.org/spec?ver=1.6&elem=visual

    object_is_static = 0
    max_contacts = 20 # maximum numnber of contact points on the object, when detecting collisions

    # Object mass format: scalar
    # Center of Mass format: [x,y,z]
    # Inertia tensor format:
    # | ixx ixy ixz |
    # | ixy iyy iyz |
    # | ixz iyz izz |
    ixx = round(inertia_tensor[0][0], 5)
    ixy = round(inertia_tensor[0][1], 5)
    ixz = round(inertia_tensor[0][2], 5)
    iyy = round(inertia_tensor[1][1], 5)
    iyz = round(inertia_tensor[1][2], 5)
    izz = round(inertia_tensor[2][2], 5)

    scale_factor = str(round(scale_factor,3))

    sdf_model_file_text = "<?xml version=\"1.0\"?>\n"
    sdf_model_file_text += \
    '<sdf version="1.6">\n \
    <model name="' + object_name + '">\n \
        <static>' + str(object_is_static) + '</static>\n \
        <self_collide>0</self_collide>\n \
        <allow_auto_disable>1</allow_auto_disable>\n \
        \n \
        <link name="link">\n \
            <gravity>1</gravity>\n \
            <self_collide>0</self_collide>\n \
            <kinematic>0</kinematic>\n \
            \n \
            <inertial>\n \
                <mass>' + str(round(mass, 2)) + '</mass>\n \
                <pose>' + \
                    str(round(center_of_mass[0],2)) + ' ' + \
                    str(round(center_of_mass[1],2)) + ' ' + \
                    str(round(center_of_mass[2],2)) + ' 0 0 0</pose>\n \
                <inertia>\n \
                    <ixx>' + str(ixx) + '</ixx>\n \
                    <ixy>' + str(ixy) + '</ixy>\n \
                    <ixz>' + str(ixz) + '</ixz>\n \
                    <iyy>' + str(iyy) + '</iyy>\n \
                    <iyz>' + str(iyz) + '</iyz>\n \
                    <izz>' + str(izz) + '</izz>\n \
                </inertia>\n \
            </inertial>\n \
            \n \
            <collision name="collision">\n \
                <max_contacts>' + str(max_contacts) + '</max_contacts>\n \
                <pose>0 0 0 0 0 0</pose>\n \
                <geometry>\n \
                    <mesh>\n \
                        <uri>' + model_stl_path + '</uri>\n \
                        <scale>' + scale_factor + ' ' + scale_factor + ' ' + scale_factor + '</scale>\n \
                    </mesh>\n \
                </geometry>\n \
            </collision>\n \
            \n \
            <visual name="visual">\n \
                <cast_shadows>1</cast_shadows>\n \
                <transparency>0</transparency>\n \
                <pose>0 0 0 0 0 0</pose>\n \
                <material>\n \
                    <lighting>1</lighting>\n \
                    <ambient>0.15 0.75 0.35 1</ambient>\n \
                    <diffuse>0.1 0.95 0.25 1</diffuse>\n \
                    <specular>0.01 0.01 0.01 1</specular>\n \
                    <emissive>0 0 0 1</emissive>\n \
                </material>\n \
                <geometry>\n \
                    <mesh>\n \
                        <uri>' + model_stl_path + '</uri>\n \
                        <scale>' + scale_factor + ' ' + scale_factor + ' ' + scale_factor + '</scale>\n \
                    </mesh>\n \
                </geometry>\n \
            </visual>\n \
        </link>\n \
    </model>\n \
</sdf>'

    # Create the file
    f = open(directory + "/" + object_name + ".sdf", "w")
    # Write the content to file
    f.write(sdf_model_file_text)
    # Close the file
    f.close()
